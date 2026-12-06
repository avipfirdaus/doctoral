// Post-processing for decks built with pptxgenjs: the Excel workbooks embedded behind native charts
// (ppt/embeddings/*.xlsx) carry the library name as creator / lastModifiedBy in docProps/core.xml.
// This rewrites those two fields to the deck author, so no library name is left in any metadata.
// Usage (after pres.writeFile and applyTheme):  await scrubEmbeddedMetadata(OUT, "avip");
const fs = require("fs");
const JSZip = require("jszip");

async function scrubEmbeddedMetadata(file, author) {
  const zip = await JSZip.loadAsync(fs.readFileSync(file));
  const names = Object.keys(zip.files).filter((n) => /^ppt\/embeddings\/[^/]+\.xlsx$/.test(n));
  for (const name of names) {
    const inner = await JSZip.loadAsync(await zip.file(name).async("nodebuffer"));
    const core = inner.file("docProps/core.xml");
    if (!core) continue;
    const xml = (await core.async("string"))
      .replace(/<dc:creator>[^<]*<\/dc:creator>/, "<dc:creator>" + author + "</dc:creator>")
      .replace(/<cp:lastModifiedBy>[^<]*<\/cp:lastModifiedBy>/, "<cp:lastModifiedBy>" + author + "</cp:lastModifiedBy>");
    inner.file("docProps/core.xml", xml);
    zip.file(name, await inner.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  }
  fs.writeFileSync(file, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  return names.length;
}

module.exports = { scrubEmbeddedMetadata };
