<template>
  <div ref="pdfview" style="height: 70vh"></div>
</template>

<script setup lang="ts">
import WebViewer from '@pdftron/pdfjs-express-viewer';
import { onMounted, ref } from 'vue';
// https://pdfjs.express/
const props = defineProps({
  pdf: String,
  fileName: {
    type: String,
    default: 'document.pdf',
  },
});
const pdfview = ref('');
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

onMounted((): void => {
  WebViewer(
    {
      path: './pdfjsexpress',
      licenseKey: pdfjsExpressViewerApiKey,
    },
    pdfview.value
  ).then((instance) => {
    instance.UI.loadDocument(base64ToBlob(props.pdf), {
      filename: props.fileName,
    });
    instance.setFitMode(instance.FitMode.FitWidth);
  });
});
</script>
