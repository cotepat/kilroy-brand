// Generated from tokens/tokens.json.
export default {
  "$comment": "The source of the Kilroy look. scripts/build.mjs turns it into dist/. Values from guide/ui-style.md (KGF's Night shift, decision 163; the title face, the four text sizes, the three control heights and the three radii: decisions 15 and 18 here). 'status' on a product: settled = decided by the owner; proposed = waiting on the owner.",
  "color": {
    "dark": {
      "bg": "#0c0d0f",
      "surface": "#131518",
      "surface-muted": "#1a1d21",
      "raise": "#23272c",
      "border": "rgba(255, 255, 255, 0.07)",
      "border-strong": "rgba(255, 255, 255, 0.13)",
      "text": "#e8e9eb",
      "text-soft": "#b4b9c0",
      "text-secondary": "#8e939b",
      "success": "#4ade80",
      "warn": "#ff8a52",
      "danger": "#ff5d6c",
      "info": "#7aa7ff",
      "fixed": "#a9c4ff"
    },
    "light": {
      "bg": "#f4f4f2",
      "surface": "#ffffff",
      "surface-muted": "#ecece9",
      "raise": "#e2e2de",
      "border": "rgba(20, 20, 20, 0.10)",
      "border-strong": "rgba(20, 20, 20, 0.18)",
      "text": "#17181a",
      "text-soft": "#3a3d42",
      "text-secondary": "#5c6068",
      "success": "#1f8a4c",
      "warn": "#c2500f",
      "danger": "#c62f3d",
      "info": "#2f62d8",
      "fixed": "#2f62d8"
    }
  },
  "products": {
    "kilroy": {
      "name": "Kilroy",
      "accent": {
        "dark": "#00c48c",
        "light": "#00a676"
      },
      "accent-ink": {
        "dark": "#04140e",
        "light": "#ffffff"
      },
      "status": "settled",
      "note": "The family's own mark: teal, as in the owner's drawing (its two pixels were #00c886 and #00b48c)."
    },
    "kfp": {
      "name": "Projection, par Kilroy",
      "accent": {
        "dark": "#5ea2ff",
        "light": "#1a5fc7"
      },
      "accent-ink": {
        "dark": "#0c0d0f",
        "light": "#ffffff"
      },
      "status": "settled",
      "note": "Formerly Kilroy FP (id kfp). In the app blue already means a link; this is the mark's colour, not a new meaning in the app."
    },
    "kgf": {
      "name": "Guitares, par Kilroy",
      "accent": {
        "dark": "#f5a524",
        "light": "#b86e00"
      },
      "accent-ink": {
        "dark": "#1a1206",
        "light": "#ffffff"
      },
      "status": "settled",
      "note": "Formerly Kilroy's Guitar Factory (id kgf). The studio's amber (decision 163)."
    },
    "ats": {
      "name": "Trading, par Kilroy",
      "accent": {
        "dark": "#9f8cff",
        "light": "#5b45d6"
      },
      "accent-ink": {
        "dark": "#140d33",
        "light": "#ffffff"
      },
      "status": "settled",
      "note": "The ATS project (id ats, the sp500 repo): the owner's own trading system, several algorithms possible, never offered to others. Away from green and red, which read as gain and loss."
    }
  },
  "type": {
    "ui": "\"Geist Variable\", \"Geist\", system-ui, -apple-system, \"Segoe UI\", sans-serif",
    "mono": "\"Geist Mono Variable\", \"Geist Mono\", ui-monospace, SFMono-Regular, Menlo, monospace",
    "title-face": "\"Barlow Semi Condensed\", \"DIN Alternate\", \"Arial Narrow\", sans-serif",
    "title-weight": 600,
    "small": "12px",
    "base": "13px",
    "head": "18px",
    "title": "28px",
    "weights": [
      400,
      500,
      600
    ],
    "wordmark": {
      "family": "Geist",
      "weight": 700,
      "tracking": "-0.04em",
      "size-to-drawing-width": 0.39,
      "gap-to-drawing-width": 0.035
    }
  },
  "radius": {
    "inner": "6px",
    "control": "8px",
    "card": "12px",
    "chip": "999px"
  },
  "control": {
    "sm": "28px",
    "md": "34px",
    "lg": "40px"
  },
  "space": {
    "xs": "8px",
    "sm": "16px",
    "md": "24px",
    "lg": "32px",
    "tight": [
      "4px",
      "12px"
    ]
  },
  "favicon": {
    "tile": "#131518",
    "ink": "#e8e9eb"
  }
};
