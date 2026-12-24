// Sala online do O Cujo. Cada código de sala vira um objeto que só repassa mensagens:
// de quem criou a sala para os convidados, e dos convidados para quem criou.
import { DurableObject } from "cloudflare:workers";

const VAZIA = 40 * 60 * 1000; // sala sem ninguém some depois de 40 minutos

export default {
  async fetch(req, env) {
    const url = new URL(req.url), m = /^\/sala\/([A-Z]{4})$/.exec(url.pathname);
    if (!m) return env.ASSETS.fetch(req);
    if (req.headers.get("Upgrade") !== "websocket") return new Response("Use o jogo para entrar na sala.", { status: 426 });
    const origem = req.headers.get("Origin"); // só o próprio site usa as salas
    if (origem && new URL(origem).host !== url.host) return new Response("Origem não permitida.", { status: 403 });
    return env.SALA.get(env.SALA.idFromName(m[1])).fetch(req);
  },
};

export class Sala extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair("ping", "pong"));
  }

  manda(ws, o) { try { ws.send(typeof o === "string" ? o : JSON.stringify(o)); } catch {} }
  dono() { return this.ctx.getWebSockets("dono").filter((w) => w.readyState === 1); }
  gente(id) { return this.ctx.getWebSockets(id ? "i:" + id : "gente").filter((w) => w.readyState === 1); }
  fecha(ws, c, t) { try { ws.close(c, t); } catch {} }

  async fetch(req) {
    const p = new URL(req.url).searchParams, chave = p.get("chave"), id = p.get("id");
    const [cliente, ws] = Object.values(new WebSocketPair()), atual = await this.ctx.storage.get("chave");
    const nega = (c, t) => { ws.accept(); ws.close(c, t); return new Response(null, { status: 101, webSocket: cliente }); };
    if (chave) {
      if (!/^[a-z0-9]{16,40}$/.test(chave)) return nega(4000, "inválida");
      if (atual && atual !== chave) return nega(4009, "ocupada");
      if (!atual) { if (p.get("volta")) return nega(4004, "não existe"); await this.ctx.storage.put("chave", chave); }
      this.dono().forEach((w) => this.fecha(w, 4001, "outra aba"));
      this.ctx.acceptWebSocket(ws, ["dono"]);
      this.manda(ws, { _: "dono", l: this.gente().map((w) => w.deserializeAttachment().id) });
      this.gente().forEach((w) => this.manda(w, { _: "dono", on: 1 }));
    } else {
      if (!atual) return nega(4004, "não existe");
      if (!/^[a-z0-9]{4,20}$/.test(id || "")) return nega(4000, "inválida");
      if (this.gente().length > 12) return nega(4008, "cheia");
      this.gente(id).forEach((w) => this.fecha(w, 4001, "outra aba"));
      this.ctx.acceptWebSocket(ws, ["gente", "i:" + id]);
      ws.serializeAttachment({ id });
      this.manda(ws, { _: "gente", on: this.dono().length ? 1 : 0 });
      this.dono().forEach((w) => this.manda(w, { p: id, _: 1 }));
    }
    return new Response(null, { status: 101, webSocket: cliente });
  }

  async webSocketMessage(ws, txt) {
    if (typeof txt !== "string" || txt === "ping") return;
    if (this.ctx.getTags(ws).includes("dono")) {
      let o; try { o = JSON.parse(txt); } catch { return; }
      if (o._ === "fim") {
        this.gente().forEach((w) => { this.manda(w, { t: "fim" }); this.fecha(w, 4004, "fechou"); });
        await this.ctx.storage.deleteAll(); this.fecha(ws, 1000, "fim"); return;
      }
      const m = JSON.stringify(o.m); (o.p === "*" ? this.gente() : this.gente(o.p)).forEach((w) => this.manda(w, m));
    } else {
      const { id } = ws.deserializeAttachment(); try { JSON.parse(txt); } catch { return; }
      this.dono().forEach((w) => this.manda(w, `{"p":"${id}","m":${txt}}`));
    }
  }

  async saiu(ws) {
    if (this.ctx.getTags(ws).includes("dono")) { if (!this.dono().filter((w) => w !== ws).length) this.gente().forEach((w) => this.manda(w, { _: "dono", on: 0 })); }
    else { const { id } = ws.deserializeAttachment(); if (!this.gente(id).filter((w) => w !== ws).length) this.dono().forEach((w) => this.manda(w, { p: id, _: 0 })); }
    if (!this.dono().concat(this.gente()).filter((w) => w !== ws).length) await this.ctx.storage.setAlarm(Date.now() + VAZIA);
  }
  async webSocketClose(ws, code) { this.fecha(ws, code === 1005 || code === 1006 ? 1000 : code); await this.saiu(ws); }
  async webSocketError(ws) { await this.saiu(ws); }
  async alarm() { if (this.dono().length || this.gente().length) await this.ctx.storage.setAlarm(Date.now() + VAZIA); else await this.ctx.storage.deleteAll(); }
}
