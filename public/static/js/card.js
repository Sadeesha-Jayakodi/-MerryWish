const card = document.getElementById("card");
const statusBox = document.getElementById("status");
const link = document.getElementById("link");
const message = card.querySelector(".msg");
message.classList.toggle("long", [...message.textContent].length > 160);

document.getElementById("download").addEventListener("click", async (event) => {
  statusBox.textContent = "Preparing your picture…";
  try {
    await document.fonts.ready;
    const image = await snapdom.toPng(card, { scale: 1080 / card.offsetWidth, dpr: 1, embedFonts: true });
    const name = event.target.dataset.name.replace(/[\\/:*?"<>|]/g, "").trim() || "Card";
    const anchor = Object.assign(document.createElement("a"), { href: image.src, download: `MerryWish-${name}.png` });
    anchor.click();
    statusBox.textContent = "Picture ready. Check your downloads.";
  } catch {
    statusBox.textContent = "Couldn't create the picture. Take a screenshot instead.";
  }
});

document.getElementById("copy").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(link.value);
    statusBox.textContent = "Link copied.";
  } catch {
    link.select();
    statusBox.textContent = "Press and hold, or use Ctrl+C, to copy the selected link.";
  }
});
