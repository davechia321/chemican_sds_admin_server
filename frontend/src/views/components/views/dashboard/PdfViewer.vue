<template>
  <div ref="pdfview" class="height-without-header">
    <v-progress-linear
      v-if="loading"
      indeterminate
      color="green"
    ></v-progress-linear>
  </div>
</template>

<script setup lang="ts">
import WebViewer from '@pdftron/pdfjs-express-viewer';
import { onMounted, ref, watch } from 'vue';
// https://pdfjs.express/
const props = defineProps({
  pdf: String,
  fileName: {
    type: String,
    default: 'document.pdf',
  },
});
const pdfview = ref('');
const instance = ref();
const loading = ref(true);

const base64ToBlob = (base64): any => {
  const bin = atob(base64.replace(/^.*,/, ''));
  const buffer = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) {
    buffer[i] = bin.charCodeAt(i);
  }
  try {
    const blob = new Blob([buffer.buffer], {
      type: 'application/pdf',
    });
    return blob;
  } catch (e) {
    return false;
  }
};

const pdfjsExpressViewerApiKey =
  process.env.VUE_APP_PDFJS_EXPRESS_VIEWER_API_KEY;

const initPdfjsExpressInstance = async () => {
  const inst = await WebViewer(
    {
      path: './pdfjsexpress',
      licenseKey: pdfjsExpressViewerApiKey,
    },
    pdfview.value
  );
  instance.value = inst;
};

const renderPdf = async () => {
  loading.value = true;
  const doc = base64ToBlob(props.pdf);
  const url = URL.createObjectURL(doc);
  await instance.value.UI.loadDocument(url, {
    filename: props.fileName,
  });
  instance.value.setFitMode(instance.value.FitMode.FitWidth);
  loading.value = false;
};

onMounted(async () => {
  await initPdfjsExpressInstance();
  await renderPdf();
});

watch(
  () => [props.pdf, props.fileName],
  async () => {
    await renderPdf();
  }
);
</script>
