// Set this to the public Hugging Face Space ID after the Space has been created,
// for example: "your-hf-username/cinemagic-ai". No API token belongs in this file.
const HF_SPACE_ID = "";
const API_NAME = "/generate_video";

const prompt = document.getElementById("prompt");
const launch = document.getElementById("launch");
const status = document.getElementById("engine-status");
const outputVideo = document.getElementById("output-video");
const resultPanel = document.getElementById("result-panel");
const downloadVideo = document.getElementById("download-video");
let clientPromise = null;

document.querySelectorAll(".chip").forEach((button) => {
  button.addEventListener("click", () => {
    prompt.value = button.dataset.prompt;
  });
});

document.getElementById("copy").addEventListener("click", async () => {
  if (!prompt.value.trim()) {
    status.textContent = "اكتب وصف الفيديو أولاً.";
    return;
  }
  try {
    await navigator.clipboard.writeText(prompt.value);
    status.textContent = "تم نسخ وصف المشهد.";
  } catch (error) {
    prompt.select();
    document.execCommand("copy");
    status.textContent = "تم نسخ وصف المشهد.";
  }
});

document.getElementById("clear").addEventListener("click", () => {
  prompt.value = "";
  status.textContent = "تم مسح وصف المشهد.";
  outputVideo.pause();
  outputVideo.removeAttribute("src");
  outputVideo.hidden = true;
  downloadVideo.hidden = true;
  resultPanel.hidden = true;
});

async function connectToSpace() {
  if (!HF_SPACE_ID) {
    throw new Error("لم يتم إنشاء Hugging Face Space وربطه بعد. لن يتم فتح Google Colab.");
  }
  if (!clientPromise) {
    clientPromise = import("https://cdn.jsdelivr.net/npm/@gradio/client/dist/index.min.js")
      .then(({ Client }) => Client.connect(HF_SPACE_ID))
      .catch((error) => {
        clientPromise = null;
        throw error;
      });
  }
  return clientPromise;
}

launch.addEventListener("click", async () => {
  const scene = prompt.value.trim();
  if (!scene) {
    status.textContent = "اكتب وصف الفيديو أو اختر أحد الاقتراحات أولاً.";
    prompt.focus();
    return;
  }

  if (!HF_SPACE_ID) {
    status.textContent = "محرك الفيديو السحابي لم يُنشأ بعد. تم تجهيز واجهة الاتصال، ولن يتم فتح Colab.";
    return;
  }

  launch.disabled = true;
  status.textContent = "جارٍ الاتصال بمحرك الفيديو...";
  outputVideo.hidden = true;
  downloadVideo.hidden = true;
  resultPanel.hidden = true;

  try {
    const client = await connectToSpace();
    status.textContent = "تم الاتصال. جارٍ توليد الفيديو؛ يعتمد الوقت على توفر ZeroGPU والحصة المتبقية.";
    const result = await client.predict(API_NAME, [scene, 12]);
    const file = result?.data?.[0];
    const videoUrl = typeof file === "string"
      ? file
      : file?.url || file?.video?.url || file?.video;

    if (typeof videoUrl !== "string" || !videoUrl) {
      throw new Error("لم يُرجع المحرك رابط فيديو صالحًا.");
    }

    outputVideo.src = videoUrl;
    resultPanel.hidden = false;
    outputVideo.hidden = false;
    outputVideo.load();
    downloadVideo.href = videoUrl;
    downloadVideo.download = "cinemagic-kids-video.mp4";
    downloadVideo.hidden = false;
    status.textContent = "اكتمل إنشاء الفيديو.";
  } catch (error) {
    status.textContent = "تعذر إنشاء الفيديو: " + (error?.message || "خطأ غير معروف");
  } finally {
    launch.disabled = false;
  }
});
