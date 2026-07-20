const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell,
  WidthType, ShadingType, AlignmentType, BorderStyle, ImageRun, PageBreak, Header, Footer,
  PageNumber, NumberFormat, VerticalAlign
} = require("docx");
const fs = require("fs");

const kpi = JSON.parse(fs.readFileSync("data/kpi_results.json", "utf8"));

const NAVY = "0B3D91";
const GOLD = "D4AF37";
const RED = "C8102E";
const GREY = "595959";
const LIGHTGREY = "F2F2F2";

function img(path, width, height) {
  return new ImageRun({ type: "png", data: fs.readFileSync(path), transformation: { width, height } });
}

function h1(text) {
  return new Paragraph({ text, heading: HeadingLevel.HEADING_1, spacing: { before: 400, after: 200 } });
}
function h2(text) {
  return new Paragraph({ text, heading: HeadingLevel.HEADING_2, spacing: { before: 300, after: 150 } });
}
function body(text, opts = {}) {
  return new Paragraph({
    children: [new TextRun({ text, size: 22, ...opts })],
    spacing: { after: 200 },
    alignment: AlignmentType.JUSTIFIED,
  });
}
function bullet(text) {
  return new Paragraph({
    children: [new TextRun({ text, size: 22 })],
    bullet: { level: 0 },
    spacing: { after: 100 },
  });
}
function caption(text) {
  return new Paragraph({
    children: [new TextRun({ text, italics: true, size: 18, color: GREY })],
    alignment: AlignmentType.CENTER,
    spacing: { after: 300 },
  });
}
function centerImg(path, w, h, cap) {
  return [
    new Paragraph({ children: [img(path, w, h)], alignment: AlignmentType.CENTER, spacing: { before: 150, after: 80 } }),
    caption(cap),
  ];
}

function kpiCell(text, opts = {}) {
  return new TableCell({
    width: { size: opts.w || 3000, type: WidthType.DXA },
    shading: opts.shade ? { type: ShadingType.CLEAR, fill: opts.shade } : undefined,
    verticalAlign: VerticalAlign.CENTER,
    margins: { top: 100, bottom: 100, left: 150, right: 150 },
    children: [new Paragraph({
      children: [new TextRun({ text, bold: opts.bold || false, size: 20, color: opts.color || "000000" })],
    })],
  });
}

function kpiTable(rows) {
  return new Table({
    columnWidths: [4500, 2500, 2500],
    width: { size: 9500, type: WidthType.DXA },
    rows: [
      new TableRow({
        children: [
          kpiCell("KPI", { w: 4500, shade: NAVY, bold: true, color: "FFFFFF" }),
          kpiCell("Value", { w: 2500, shade: NAVY, bold: true, color: "FFFFFF" }),
          kpiCell("Interpretation", { w: 2500, shade: NAVY, bold: true, color: "FFFFFF" }),
        ],
      }),
      ...rows.map((r, i) => new TableRow({
        children: [
          kpiCell(r[0], { w: 4500, shade: i % 2 === 0 ? LIGHTGREY : "FFFFFF" }),
          kpiCell(r[1], { w: 2500, shade: i % 2 === 0 ? LIGHTGREY : "FFFFFF", bold: true }),
          kpiCell(r[2], { w: 2500, shade: i % 2 === 0 ? LIGHTGREY : "FFFFFF" }),
        ],
      })),
    ],
  });
}

const doc = new Document({
  styles: {
    default: { document: { run: { font: "Calibri" } } },
  },
  sections: [
    // ---------------- TITLE PAGE ----------------
    {
      properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
      children: [
        new Paragraph({ spacing: { before: 2000 }, children: [] }),
        new Paragraph({
          children: [new TextRun({ text: "ATLANTIC RECORDING CORPORATION", bold: true, size: 28, color: NAVY })],
          alignment: AlignmentType.CENTER,
        }),
        new Paragraph({
          children: [new TextRun({ text: "in partnership with Unified Mentor", size: 20, color: GREY, italics: true })],
          alignment: AlignmentType.CENTER, spacing: { after: 800 },
        }),
        new Paragraph({
          children: [new TextRun({ text: "Audience Sensitivity, Content Compliance", bold: true, size: 40, color: "000000" })],
          alignment: AlignmentType.CENTER, spacing: { after: 100 },
        }),
        new Paragraph({
          children: [new TextRun({ text: "& Format Preference Analysis", bold: true, size: 40, color: "000000" })],
          alignment: AlignmentType.CENTER, spacing: { after: 100 },
        }),
        new Paragraph({
          children: [new TextRun({ text: "of the France Top 50 Playlist", bold: true, size: 32, color: NAVY })],
          alignment: AlignmentType.CENTER, spacing: { after: 600 },
        }),
        new Paragraph({
          children: [new TextRun({ text: "A Research Paper on Content Strategy for the French Music Market", size: 22, italics: true, color: GREY })],
          alignment: AlignmentType.CENTER, spacing: { after: 1600 },
        }),
        new Paragraph({
          children: [new TextRun({ text: "Prepared by: Prekshitha", size: 22, bold: true })],
          alignment: AlignmentType.CENTER,
        }),
        new Paragraph({
          children: [new TextRun({ text: "Dataset: France Top 50 Daily Playlist Snapshots (May 2024 – Nov 2025)", size: 20 })],
          alignment: AlignmentType.CENTER,
        }),
        new Paragraph({
          children: [new TextRun({ text: "555 days · 27,799 chart entries · 695 unique songs · 324 artists", size: 20, color: GREY })],
          alignment: AlignmentType.CENTER, spacing: { after: 200 },
        }),
        new Paragraph({
          children: [new TextRun({ text: "July 2026", size: 20, color: GREY })],
          alignment: AlignmentType.CENTER,
        }),
        new Paragraph({ children: [new PageBreak()] }),
      ],
    },
    // ---------------- MAIN BODY ----------------
    {
      properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
      headers: {
        default: new Header({ children: [new Paragraph({
          children: [new TextRun({ text: "Atlantic Recording Corporation — France Top 50 Content Analysis", size: 16, color: GREY })],
          alignment: AlignmentType.RIGHT,
        })] }),
      },
      footers: {
        default: new Footer({ children: [new Paragraph({
          alignment: AlignmentType.CENTER,
          children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: GREY })],
        })] }),
      },
      children: [
        h1("1. Executive Summary"),
        body(`This research paper analyzes 555 consecutive daily snapshots of the France Top 50 Spotify chart (18 May 2024 – 27 November 2025), covering 27,799 chart entries across 695 unique songs and 324 artists, to answer four questions central to Atlantic Recording Corporation's France strategy: how explicit content performs relative to clean tracks, whether the French market favors singles or album tracks, how song duration relates to chart acceptance, and whether large albums dilute or strengthen individual track performance.`),
        body(`The data tells a more nuanced story than the "cautious France" narrative often assumed in industry conversation. Explicit tracks are not rejected by French listeners — they make up ${kpi.explicit_share_pct}% of all chart entries and are actually over-represented in the Top 10 (${kpi.explicit_pct_by_tier["Top 10"]}%) relative to the Top 50 average. However, on a pure popularity-score basis, clean tracks outperform explicit tracks (${kpi.avg_popularity_clean} vs ${kpi.avg_popularity_explicit} average popularity), suggesting explicit tracks enter the chart more aggressively but clean tracks sustain broader appeal.`),
        body(`Format-wise, the market is close to balanced (${kpi.single_share_pct}% single tracks vs ${kpi.album_share_pct}% album tracks), but singles carry meaningfully higher average popularity (${kpi.avg_popularity_single} vs ${kpi.avg_popularity_album}). Album size shows a clear dilution effect: popularity declines as album track count increases (correlation of ${kpi.correlation_total_tracks_popularity}), with large albums (20+ tracks) scoring ${kpi.avg_popularity_by_album_size["Large Album (20+)"]} on average versus ${kpi.avg_popularity_by_album_size["Single Track"]} for standalone singles. Song duration is highly standardized around ${kpi.avg_duration_min} minutes, with the "Medium" 2.5–3.5 minute band dominating (${kpi.duration_bucket_distribution_pct["Medium (2.5-3.5 min)"]}% of entries), consistent with playlist-optimized streaming-era song lengths rather than a distinctly French preference.`),
        body(`These findings directly inform release strategy: lead French pushes with singles or lean EPs rather than large album drops, do not treat explicit content as a compliance liability for chart entry (though clean content sustains popularity better over time), and target the 2.5–3.5 minute run time as the market-standard format.`),

        h1("2. Background & Problem Statement"),
        body(`The French music market is often characterized by strong cultural sensitivity, greater scrutiny of explicit lyrical content, a preference for structured album formats, and long-term catalog engagement. For Atlantic Recording Corporation, understanding whether these characteristics hold true in observed chart behavior — rather than assumption — is essential for release format decisions, explicit-content risk management, playlist pitching strategy, and localization of global releases.`),
        body(`Despite daily access to France Top 50 playlist data, Atlantic lacked a structured, quantified view of how explicit content performs relative to clean tracks, whether the chart favors singles or album tracks, how song duration aligns with listener acceptance, and whether larger albums dilute or strengthen individual track performance. This paper closes that gap using 18 months of continuous chart data.`),

        h1("3. Data & Methodology"),
        h2("3.1 Dataset Overview"),
        body(`The dataset consists of daily France Top 50 playlist snapshots, with each row representing one song's position on one specific date. Fields include date, chart position (1–50), song title, artist, an Atlantic-internal popularity score, track duration in milliseconds, album type (single/album), total tracks on the parent album, and an explicit-content flag.`),
        h2("3.2 Data Preparation"),
        bullet("Removed 1 row with a missing song title (data entry gap)."),
        bullet("Converted date strings to proper date objects and duration from milliseconds to minutes."),
        bullet("Standardized album_type labels, folding the rare 'compilation' category (9 rows, 0.03%) into 'album' since compilations are structurally multi-track releases."),
        bullet("Restricted analysis to valid chart positions 1–50 (a small number of tie-break duplicate entries beyond position 50 were excluded)."),
        bullet("Engineered duration buckets (Short <2.5 min, Medium 2.5–3.5 min, Long >3.5 min), rank tiers (Top 10 / Top 25 / Top 50), and album-size buckets (Single Track, Small 2–10, Medium 11–20, Large 20+) to support segmented analysis."),
        body(`After cleaning, the working dataset contains 27,799 entries spanning 555 unique chart days, 695 unique songs, and 324 unique artists — a robust base for trend and distribution analysis.`),

        h1("4. Explicit Content Sensitivity Analysis"),
        body(`Contrary to the assumption that the French market is strongly averse to explicit lyrics, explicit tracks make up the majority of chart entries.`),
        ...centerImg("charts/01_explicit_share.png", 380, 380, "Figure 1. Explicit vs Clean Content Share across all chart entries."),
        body(`Explicit content is, if anything, more concentrated at the top of the chart. The Top 10 shows the highest explicit share (${kpi.explicit_pct_by_tier["Top 10"]}%), declining slightly through the Top 25 (${kpi.explicit_pct_by_tier["Top 25"]}%) and stabilizing across the full Top 50 (${kpi.explicit_pct_by_tier["Top 50"]}%).`),
        ...centerImg("charts/02_explicit_by_tier.png", 400, 290, "Figure 2. Explicit content share by chart rank tier."),
        body(`However, chart presence and popularity are not the same thing. When comparing the Atlantic popularity score directly, clean tracks average ${kpi.avg_popularity_clean} versus ${kpi.avg_popularity_explicit} for explicit tracks — a meaningful gap. This suggests explicit tracks can break into the chart (often via viral rap/drill momentum) but clean tracks tend to sustain wider, more durable popularity.`),
        ...centerImg("charts/03_popularity_explicit_vs_clean.png", 380, 280, "Figure 3. Popularity score distribution — Clean vs Explicit tracks."),
        h2("Key takeaway"),
        body(`Explicit content is not a chart-entry risk in France — it is a mainstream, even dominant, category at the top of the chart. But for campaigns prioritizing sustained popularity over peak virality, clean content has a measurable edge.`),

        h1("5. Release Format Preference Analysis"),
        body(`The chart is close to evenly split between single tracks (${kpi.single_share_pct}%) and album tracks (${kpi.album_share_pct}%), which does not support a strong "album-only" French preference in raw representation.`),
        ...centerImg("charts/04_format_share.png", 380, 380, "Figure 4. Single vs Album track representation."),
        body(`Where format matters more is in performance: singles average a popularity score of ${kpi.avg_popularity_single} against ${kpi.avg_popularity_album} for album tracks. Singles also modestly increase their share of entries when moving from the broader Top 50 (${kpi.format_pct_by_tier.single["Top 50"]}%) toward the Top 10 (${kpi.format_pct_by_tier.single["Top 10"]}%), suggesting singles compete more effectively for the highest chart positions.`),
        ...centerImg("charts/05_format_by_tier.png", 380, 280, "Figure 5. Format mix (Single vs Album) by rank tier."),
        h2("Key takeaway"),
        body(`Singles outperform album tracks on both popularity score and top-tier concentration. A single-first or lean-EP release strategy is better supported by the data than a large structured album approach for chart-focused campaigns.`),

        h1("6. Album Structure Impact Analysis"),
        body(`Album size shows a clear and consistent dilution pattern. Single tracks make up the largest share of entries (${kpi.album_size_distribution_pct["Single Track"]}%), followed closely by medium albums of 11–20 tracks (${kpi.album_size_distribution_pct["Medium Album (11-20)"]}%).`),
        ...centerImg("charts/06_album_size_distribution.png", 420, 260, "Figure 6. Distribution of album sizes across chart entries."),
        body(`Popularity declines as album size increases: standalone singles average ${kpi.avg_popularity_by_album_size["Single Track"]}, small albums ${kpi.avg_popularity_by_album_size["Small Album (2-10)"]}, medium albums ${kpi.avg_popularity_by_album_size["Medium Album (11-20)"]}, and large albums (20+ tracks) fall to ${kpi.avg_popularity_by_album_size["Large Album (20+)"]}. The correlation between total track count and popularity is ${kpi.correlation_total_tracks_popularity}, a moderate negative relationship confirming a real dilution effect rather than noise.`),
        ...centerImg("charts/07_popularity_by_album_size.png", 420, 260, "Figure 7. Average popularity score by album size bucket."),
        h2("Key takeaway"),
        body(`Larger albums measurably dilute individual track performance. Tracks from albums over 20 songs score roughly 15% below standalone singles on average (Album Size Impact Index = ${kpi.album_size_impact_index}). Front-loading promotion on 2–3 lead tracks from large releases is likely to outperform a "let the whole album compete" approach.`),

        h1("7. Song Duration Preference Analysis"),
        body(`Song duration is tightly standardized: the average chart entry runs ${kpi.avg_duration_min} minutes (median ${kpi.median_duration_min}), with the vast majority (${kpi.duration_bucket_distribution_pct["Medium (2.5-3.5 min)"]}%) falling in the 2.5–3.5 minute "Medium" band.`),
        ...centerImg("charts/08_duration_histogram.png", 420, 260, "Figure 8. Distribution of song duration (minutes) across all chart entries."),
        body(`Popularity by duration bucket shows Long tracks (>3.5 min) scoring highest on average (${kpi.avg_popularity_by_duration_bucket["Long (>3.5 min)"]}), narrowly ahead of Short tracks (${kpi.avg_popularity_by_duration_bucket["Short (<2.5 min)"]}) and Medium tracks (${kpi.avg_popularity_by_duration_bucket["Medium (2.5-3.5 min)"]}). The differences are small, and average duration is nearly identical across Top 10, Top 25, and Top 50 tiers (${kpi.avg_duration_by_tier["Top 10"]}, ${kpi.avg_duration_by_tier["Top 25"]}, ${kpi.avg_duration_by_tier["Top 50"]} minutes respectively) — duration is not a strong differentiator of chart rank.`),
        ...centerImg("charts/09_popularity_by_duration.png", 380, 280, "Figure 9. Average popularity score by duration bucket."),
        h2("Key takeaway"),
        body(`There is no evidence of a distinctly French duration preference beyond the global streaming-era norm of roughly 3 minutes. Duration should be treated as a secondary lever, not a primary one, in France-specific release planning.`),

        h1("8. Content Attribute Concentration Analysis"),
        body(`Comparing content profiles across Top 10, Top 25, and Top 50 reveals that the Top 10 is the most explicit-heavy and single-heavy tier, while duration stays essentially flat across all tiers — indicating that explicitness and format, not duration, are the attributes that shift most with rank.`),
        ...centerImg("charts/10_content_concentration.png", 420, 280, "Figure 10. Explicit % and Single % concentration across rank tiers."),
        kpiTable([
          ["Top 10 — Explicit share", `${kpi.content_profile_by_tier["Top 10"].explicit_pct}%`, "Highest of all tiers"],
          ["Top 10 — Single share", `${kpi.content_profile_by_tier["Top 10"].single_pct}%`, "Above Top 50 average"],
          ["Top 10 — Avg. duration", `${kpi.content_profile_by_tier["Top 10"].avg_duration_min} min`, "Matches full-chart average"],
          ["Top 25 — Explicit share", `${kpi.content_profile_by_tier["Top 25"].explicit_pct}%`, "Mid-range"],
          ["Top 50 — Explicit share", `${kpi.content_profile_by_tier["Top 50"].explicit_pct}%`, "Baseline market rate"],
        ]),
        new Paragraph({ text: "", spacing: { after: 200 } }),
        body(`France's "preferred content profile" for top-tier chart success, based on this data, is: explicit-leaning, single-format, standard ~3-minute runtime. This directly challenges the assumption that clean content and album structure are prerequisites for French chart success.`),

        h1("9. Key Performance Indicators (KPI) Summary"),
        kpiTable([
          ["Explicit Content Share", `${kpi.explicit_share_pct}%`, "Majority of chart entries are explicit"],
          ["Clean Content Dominance Ratio", `${kpi.clean_dominance_ratio}`, "Clean-to-explicit entry ratio (<1 = explicit-majority)"],
          ["Single vs Album Track Ratio", `${kpi.single_album_ratio}`, "Near-balanced format split"],
          ["Average Song Duration", `${kpi.avg_duration_min} min`, "Standard streaming-era length"],
          ["Album Size Impact Index", `${kpi.album_size_impact_index}`, "Large albums ~15% below single-track popularity"],
          ["Content Acceptance Score (Clean)", `${kpi.content_acceptance_score_clean}`, "Rank-aligned preference score, clean tracks"],
          ["Content Acceptance Score (Explicit)", `${kpi.content_acceptance_score_explicit}`, "Rank-aligned preference score, explicit tracks"],
        ]),

        h1("10. Recommendations for Atlantic Recording Corporation"),
        bullet("Do not treat explicit content as a French compliance barrier for chart placement — it is the majority category, especially in the Top 10. Reserve clean edits for radio, brand partnerships, and sustained-popularity campaigns where the data shows a real advantage."),
        bullet("Favor a single-first or short-EP release strategy for France-focused pushes; singles outperform album tracks on both popularity and top-tier chart share."),
        bullet("For album campaigns, concentrate promotional spend on 2–3 lead tracks rather than spreading it evenly across large tracklists (20+ tracks), which show a measurable popularity dilution effect."),
        bullet("Target a 2.5–3.5 minute runtime as the market-standard format; duration is not a meaningful lever for differentiating French chart performance beyond this norm."),
        bullet("Use the Content Acceptance Score and rank-tier profiles as an ongoing pitching benchmark when proposing new France releases to local playlist curators."),

        h1("11. Conclusion"),
        body(`This analysis of 18 months of France Top 50 chart data shows that several common assumptions about the French music market — strict explicit-content aversion and a strong album-format preference — are not well supported by observed chart behavior. Instead, the data points to an explicit-tolerant, single-favoring, duration-standardized market where large album structures dilute individual track performance. These findings give Atlantic Recording Corporation a concrete, evidence-based foundation for France-specific release format decisions, explicit-content risk management, and playlist pitching strategy going forward.`),
      ],
    },
  ],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync("Research_Paper_France_Top50_Analysis.docx", buf);
  console.log("Saved Research_Paper_France_Top50_Analysis.docx");
});
