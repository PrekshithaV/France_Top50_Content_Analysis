const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell,
  WidthType, ShadingType, AlignmentType, ImageRun, Header, Footer, VerticalAlign
} = require("docx");
const fs = require("fs");
const kpi = JSON.parse(fs.readFileSync("data/kpi_results.json", "utf8"));

const NAVY = "0B3D91";
const GOLD = "D4AF37";
const GREY = "595959";
const LIGHTGREY = "F2F2F2";

function img(path, w, h) {
  return new ImageRun({ type: "png", data: fs.readFileSync(path), transformation: { width: w, height: h } });
}
function h1(text) { return new Paragraph({ text, heading: HeadingLevel.HEADING_1, spacing: { before: 300, after: 150 } }); }
function body(text) {
  return new Paragraph({ children: [new TextRun({ text, size: 22 })], spacing: { after: 180 }, alignment: AlignmentType.JUSTIFIED });
}
function bullet(text) {
  return new Paragraph({ children: [new TextRun({ text, size: 22 })], bullet: { level: 0 }, spacing: { after: 100 } });
}
function statCell(label, value) {
  return new TableCell({
    width: { size: 2375, type: WidthType.DXA },
    shading: { type: ShadingType.CLEAR, fill: LIGHTGREY },
    verticalAlign: VerticalAlign.CENTER,
    margins: { top: 200, bottom: 200, left: 100, right: 100 },
    children: [
      new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: value, bold: true, size: 32, color: NAVY })] }),
      new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: label, size: 16, color: GREY })] }),
    ],
  });
}

const doc = new Document({
  styles: { default: { document: { run: { font: "Calibri" } } } },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    headers: { default: new Header({ children: [new Paragraph({
      children: [new TextRun({ text: "ATLANTIC RECORDING CORPORATION — EXECUTIVE SUMMARY", bold: true, size: 16, color: NAVY })],
    })] }) },
    footers: { default: new Footer({ children: [new Paragraph({
      alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: "Prepared for government & regulatory stakeholders · France Top 50 Content Analysis · July 2026", size: 16, color: GREY })],
    })] }) },
    children: [
      new Paragraph({ children: [new TextRun({ text: "France Top 50 Playlist: Content Compliance & Format Findings", bold: true, size: 34, color: NAVY })], spacing: { after: 100 } }),
      new Paragraph({ children: [new TextRun({ text: "Executive Summary — Audience Sensitivity, Content Compliance & Format Preference Analysis", italics: true, size: 22, color: GREY })], spacing: { after: 400 } }),

      body(`Atlantic Recording Corporation conducted a data-driven review of 555 consecutive days of official France Top 50 chart data (18 May 2024 – 27 November 2025) to assess how explicit content, release format, and song structure align with French audience acceptance and content compliance norms. This summary presents the findings most relevant to regulatory and cultural-compliance stakeholders.`),

      new Table({
        columnWidths: [2375, 2375, 2375, 2375],
        width: { size: 9500, type: WidthType.DXA },
        rows: [
          new TableRow({ children: [
            statCell("Chart Entries Analyzed", "27,799"),
            statCell("Days Covered", "555"),
            statCell("Unique Songs", "695"),
            statCell("Unique Artists", "324"),
          ]}),
        ],
      }),
      new Paragraph({ text: "", spacing: { after: 300 } }),

      h1("Content Compliance Findings"),
      bullet(`Explicit-flagged content represents ${kpi.explicit_share_pct}% of all chart entries, making it the majority content category rather than a minority or fringe presence.`),
      bullet(`Explicit content is most concentrated at the top of the chart: ${kpi.explicit_pct_by_tier["Top 10"]}% of Top 10 entries are explicit, compared with ${kpi.explicit_pct_by_tier["Top 50"]}% across the full Top 50.`),
      bullet(`Despite this chart presence, clean content achieves a higher average popularity score (${kpi.avg_popularity_clean} vs ${kpi.avg_popularity_explicit}), indicating broader sustained audience reach for compliant content.`),

      h1("Format & Structure Findings"),
      bullet(`Single-track releases (${kpi.single_share_pct}%) and album-track releases (${kpi.album_share_pct}%) are close to evenly represented on the chart, without a strong structural bias toward either format.`),
      bullet(`Singles outperform album tracks in average popularity (${kpi.avg_popularity_single} vs ${kpi.avg_popularity_album}).`),
      bullet(`Larger albums (20+ tracks) show reduced average track popularity (${kpi.avg_popularity_by_album_size["Large Album (20+)"]}) compared to standalone singles (${kpi.avg_popularity_by_album_size["Single Track"]}), a measurable dilution effect (correlation ${kpi.correlation_total_tracks_popularity}).`),
      bullet(`Song duration is highly standardized at an average of ${kpi.avg_duration_min} minutes, consistent with global streaming norms rather than a distinct national pattern.`),

      h1("Compliance & Policy Implications"),
      body(`These findings indicate that explicit-content prevalence on the French chart is a market reality rather than an anomaly, and should inform proportionate content-labeling and audience-protection measures rather than assumptions of low explicit-content volume. The data supports continued reliance on existing explicit-content flagging and age-appropriate labeling mechanisms already in place across streaming platforms, applied consistently given the scale of explicit content observed.`),

      h1("Recommendation"),
      body(`Atlantic Recording Corporation recommends that content classification and labeling practices remain calibrated to the observed reality that explicit content is a majority, high-visibility category on the France Top 50 — reinforcing the importance of accurate, consistent explicit-content flagging at the point of release and distribution.`),
    ],
  }],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync("Executive_Summary_France_Top50.docx", buf);
  console.log("Saved Executive_Summary_France_Top50.docx");
});
