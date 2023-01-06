<template>
  <div>
    <link rel="resource" type="application/l10n" href="/pdfviewer.properties" />
    <vue-pdf-app
      style="height: 88vh"
      :config="pdfConfig"
      @open="openPdfHandler"
      @pages-rendered="pdfPagesRenderedHandler"
      :pdf="pdf"
      :file-name="fileName"
      :page-scale="pdpageScalefApp"
    ></vue-pdf-app>
  </div>
</template>

<script setup lang="ts">
import VuePdfApp from 'vue-pdf-app';
import 'vue-pdf-app/dist/icons/main.css';

// [ vue-pdf-app ] VUEjs v2 PDF viewer based on Mozilla's PDFJS.
// https://github.com/sandanat/vue-pdf-app

const props = defineProps({
  pdf: String,
  fileName: {
    type: String,
    default: 'document.pdf',
  },
  pdpageScalefApp: {
    type: String,
    default: 'page-fit',
  },
});

// "page-width"
// "auto"
// "page-fit"
// 1; // 100%;
// 0.2 // 20%;
// "page-actual"
// "page-height"
const changePageScale = (pdpageScalefApp: string | number) => {
  setTimeout(() => (_pdfApp.pdfViewer.currentScaleValue = pdpageScalefApp));
};

defineExpose({
  changePageScale,
});

let _pdfApp: any;

const openPdfHandler = (pdfApp: any) => {
  const pdpageScalefApp = props.pdpageScalefApp;
  setTimeout(() => (pdfApp.pdfViewer.currentScaleValue = pdpageScalefApp));
};

const pdfPagesRenderedHandler = (pdfApp: any) => {
  const pdpageScalefApp = props.pdpageScalefApp;
  setTimeout(() => (pdfApp.pdfViewer.currentScaleValue = pdpageScalefApp));
};

const pdfConfig = {
  sidebar: {
    viewThumbnail: true,
    viewOutline: false,
    viewAttachments: false,
  },
  secondaryToolbar: {
    secondaryPresentationMode: false,
    secondaryOpenFile: false,
    secondaryPrint: true,
    secondaryDownload: true,
    secondaryViewBookmark: false,
    firstPage: true,
    lastPage: true,
    pageRotateCw: true,
    pageRotateCcw: true,
    cursorSelectTool: true,
    cursorHandTool: true,
    scrollVertical: true,
    scrollHorizontal: false,
    scrollWrapped: false,
    spreadNone: true,
    spreadOdd: false,
    spreadEven: false,
    documentProperties: false,
  },
  toolbar: {
    toolbarViewerLeft: {
      findbar: true,
      previous: true,
      next: true,
      pageNumber: true,
    },
    toolbarViewerRight: {
      presentationMode: true,
      openFile: false,
      print: true,
      download: true,
      viewBookmark: false,
    },
    toolbarViewerMiddle: {
      zoomOut: true,
      zoomIn: true,
      scaleSelectContainer: true,
    },
  },
  errorWrapper: true,
};
</script>
