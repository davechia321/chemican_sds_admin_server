<template>
    <div>
        <link rel="resource" type="application/l10n" href="/pdfviewer.properties" />
        <vue-pdf-app style="height: 70vh;" :config="pdfConfig" @open="openPdfHandler"
            @pages-rendered="pdfPagesRenderedHandler" :pdf="pdf" :file-name="fileName"></vue-pdf-app>
    </div>
</template>


<script setup lang="ts">
import "vue-pdf-app/dist/icons/main.css";
import VuePdfApp from "vue-pdf-app";

// [ vue-pdf-app ] VUEjs v2 PDF viewer based on Mozilla's PDFJS.
// https://github.com/sandanat/vue-pdf-app

interface Props {
    pdf?: ArrayBuffer,
    fileName?: string
}
const {
    pdf,
    fileName = "document.pdf"
} = defineProps<Props>()

// "page-width"
// "auto"
// "page-fit"
// 1; // 100%;
// 0.2 // 20%;
// "page-actual"
// "page-height"
const changePageScale = (pdpageScalefApp: string | number) => {
    setTimeout(() => (_pdfApp.pdfViewer.currentScaleValue = pdpageScalefApp));
}

defineExpose({
    changePageScale
})

let _pdfApp: any;

const openPdfHandler = (pdfApp: any) => {
    _pdfApp = pdfApp;
    setTimeout(() => (_pdfApp.pdfViewer.currentScaleValue = "auto"));
}

const pdfPagesRenderedHandler = (pdfApp: any) => {
    setTimeout(() => {
        // handl page renderd
    });
}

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
            
        