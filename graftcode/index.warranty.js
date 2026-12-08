const data = require("./data.json");

// Replacement requests live in memory: they exist only to prove the write path, and reset when the gateway restarts.
const requests = [];

const num = (v) => (v === undefined || v === null || v === "" ? undefined : Number(v));
const str = (v) => (v === undefined || v === null || v === "" ? undefined : String(v));
// Graftcode's MCP layer returned "<unsupported value>" for arrays and objects (its output schema allows only string, integer, number),
// so every method returns its result as JSON text.
const out = (v) => JSON.stringify(v);

/** IT operations: support tickets and company assets (laptops and servers). */
class ItOps {
  /**
   * List support tickets, optionally filtered. Returns JSON text.
   * @param {string} status open, in_progress, resolved, or unresolved (open and in_progress together). Omit for all.
   * @param {string} severity low, medium or high. Omit for all.
   * @param {number} assetId Only tickets for this asset id. Omit for all.
   */
  static listTickets(status, severity, assetId) {
    const s = str(status), v = str(severity), a = num(assetId);
    return out(data.tickets.filter((t) =>
      (!s || (s === "unresolved" ? t.status !== "resolved" : t.status === s)) && (!v || t.severity === v) && (a === undefined || t.asset_id === a)));
  }

  /**
   * List the tickets that have exactly this status. Returns JSON text.
   * @param {string} status open, in_progress, resolved, or unresolved (open and in_progress together).
   */
  static ticketsByStatus(status) {
    const s = str(status);
    return out(data.tickets.filter((t) => (s === "unresolved" ? t.status !== "resolved" : t.status === s)));
  }

  /** List every asset (laptops and servers) with its owner, criticality and warranty expiry date. Returns JSON text. */
  static listAssets() {
    return out(data.assets);
  }

  /**
   * List the assets with this criticality. Returns JSON text.
   * @param {string} level low, medium, high or business_critical.
   */
  static assetsByCriticality(level) {
    return out(data.assets.filter((a) => a.criticality === str(level)));
  }

  /**
   * Get one asset by id, including its warranty expiry date. Returns JSON text.
   * @param {number} assetId The asset id.
   */
  static getAsset(assetId) {
    return out(data.assets.find((a) => a.id === num(assetId)) || null);
  }

  /**
   * Create a replacement request for an asset. This changes data. Returns JSON text.
   * @param {number} assetId The id of the asset to replace.
   * @param {string} reason Why the asset should be replaced.
   */
  static createReplacementRequest(assetId, reason) {
    const r = { id: requests.length + 1, assetId: num(assetId), reason: str(reason) || "Repeated faults" };
    requests.push(r);
    return out({ ok: true, requestId: r.id });
  }
  /**
   * Get the warranty claims history of an asset. Returns JSON text.
   * @param {number} assetId The asset id.
   */
  static warrantyHistory(assetId) {
    const claims = { 3: [{ date: "2026-03-14", issue: "battery swelling" }, { date: "2026-08-02", issue: "keyboard failure" }] };
    const a = data.assets.find((x) => x.id === num(assetId));
    return out(a ? { assetId: a.id, purchaseDate: a.purchase_date, warrantyExpiry: a.warranty_expiry, claims: claims[a.id] || [] } : null);
  }
}

module.exports = { ItOps };
