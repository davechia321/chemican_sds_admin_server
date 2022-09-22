<template>
    <div class="d-flex flex-column pt-5 col-12 ">
        <div class="d-flex flex-row align-center">
            <v-text-field class="custom-form-item" label="◯◯◯で検索" prepend-inner-icon="mdi-magnify" single-line outlined
                hide-details dense>
            </v-text-field>
            <v-btn class="ml-5 custom-form-item" outlined>
                <v-icon left>
                    mdi-filter-outline
                </v-icon>
                詳細検索
            </v-btn>
            <v-spacer></v-spacer>
            <div class="d-flex flex-row align-center text-center pdf-display-selector">
                <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
                <v-select class="custom-form-item overflow-visible" :items="pdfDisplayOptions" item-text="name"
                    item-value="value" v-model="selectedPdfDisplayOption" hide-details dense outlined label="">
                </v-select>
            </div>
        </div>
        <div class="d-flex flex-row">
            <div class="col">
                <v-simple-table class="table-content ">
                    <thead>
                        <tr>
                            <th class="text-left">
                                詳細
                            </th>
                            <th class="text-left">
                                PDF名
                            </th>
                            <th class="text-left">
                                製品名
                            </th>
                            <th class="text-left">
                                発行企業
                            </th>
                            <th class="text-left">
                                最終更新日
                            </th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="item in safetyDataSheets" :key="item.id">
                            <td>
                                <v-icon>mdi-file-document-outline</v-icon>
                            </td>
                            <td>{{ item.pdfName }}</td>
                            <td>{{ item.productName }}</td>
                            <td>{{ item.companyName }}</td>
                            <td>{{ formatDate(item.updatedAt) }}
                                <v-chip label class="date-orber-chip">{{overageWarning(item.updatedAt)}}</v-chip>
                            </td>
                        </tr>
                    </tbody>
                </v-simple-table>
            </div>
            <div
                v-bind:class="{'d-none': selectedPdfDisplayOption ==='none', 'col-6': selectedPdfDisplayOption ==='default', 'col-4': selectedPdfDisplayOption === 'min', 'col-8': selectedPdfDisplayOption === 'max'}">
                <link rel="resource" type="application/l10n" href="/pdfviewer.properties" />
                <vue-pdf-app v-if="selectedPdfDisplayOption != 'none'" style="height: 70vh;" :config="pdfConfig"
                    @open="openPdfHandler" @pages-rendered="pdfPagesRenderedHandler" :pdf="pdfBlob.data"></vue-pdf-app>
            </div>
        </div>
    </div>
</template>
  
<script setup lang="ts">
import { ref, reactive, watch } from "vue";
import "vue-pdf-app/dist/icons/main.css";
import VuePdfApp from "vue-pdf-app";
import axios from 'axios';

const pdfDisplayOptions: Array<Object> =
    [{ value: 'none', name: 'なし' },
    { value: 'default', name: '標準' },
    { value: 'max', name: '拡大' },
    { value: 'min', name: '縮小' }
    ];

// [ vue-pdf-app ] VUEjs v2 PDF viewer based on Mozilla's PDFJS.
// https://github.com/sandanat/vue-pdf-app

let _pdfApp: any;

const selectedPdfDisplayOption = ref<string>('none');
watch(
    selectedPdfDisplayOption,
    (selectedPdfDisplayOption, prevObj) => {
        if (_pdfApp) {
            setTimeout(() => {
                if (selectedPdfDisplayOption == 'max') {
                    _pdfApp.pdfViewer.currentScaleValue = "page-width"
                    // _pdfApp.pdfViewer.currentScaleValue = "auto"
                } else {
                    _pdfApp.pdfViewer.currentScaleValue = "page-fit"

                }
                // _pdfApp.pdfViewer.currentScaleValue = 1; // 100%;
                // _pdfApp.pdfViewer.currentScaleValue = 0.2 // 20%;
                // _pdfApp.pdfViewer.currentScaleValue = "page-actual"
                // _pdfApp.pdfViewer.currentScaleValue = "page-height"
            });
        }
    }
);

const pdfBlob = reactive({
    data: null
});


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

const openPdfHandler = (pdfApp: any) => {
    console.log(pdfApp);
    _pdfApp = pdfApp;
}

const pdfPagesRenderedHandler = (pdfApp: any) => {
    setTimeout(() => {
        // handl page renderd
    });
}

interface SafetyDataSheet {
    id: string;
    pdfName: string;
    productName: string;
    companyName: string;
    updatedAt: number;
}


// load sample pdf
const getPdf = () => {
    axios({
        url: '/sample_edit.pdf', method: 'GET', responseType: 'arraybuffer',
    }).then((response) => pdfBlob.data = response.data);
};
getPdf()

const safetyDataSheets: SafetyDataSheet[] =
    [
        {
            id: 'id0001',
            pdfName: 'dagawie3ahrop',
            productName: '高純度アンモニアガス',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime()
        },
        {
            id: 'id0002',
            pdfName: 'boimawrbd',
            productName: 'ポリクロロロビフェニル',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime() - 100000000000
        },
        {
            id: 'id0003',
            pdfName: 'wepojsdagmaorg',
            productName: 'PBC129とPBC8122の混合',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime() - 200000000000
        },
        {
            id: 'id0004',
            pdfName: 'oe3hoir49',
            productName: 'PBC129とPBC8122の混合',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime() - 205000000000
        },
        {
            id: 'id0005',
            pdfName: 'wepojsdagmaorg',
            productName: 'PBC129とPBC8122の混合',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime() - 300000000000
        }
    ];

const formatDate = (dateTime: number): string => {
    return new Intl.DateTimeFormat("ja-JP",
        { year: "numeric", month: "numeric", day: "numeric" })
        .format(new Date(dateTime));
}

const overageWarning = (updatedAt: number): string => {
    return new Date().getTime() - updatedAt > (157680000 * 1000) ?
        '5年経過' : '';
}

</script>
        
    