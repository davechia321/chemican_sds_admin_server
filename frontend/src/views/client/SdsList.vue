<template>
    <v-main class="d-flex flex-row fill-height ">
        <div class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container">
            <div class="d-flex flex-row align-center">
                <v-text-field class="custom-form-item" label="◯◯◯で検索" prepend-inner-icon="mdi-magnify" single-line
                    outlined hide-details dense autocomplete="off">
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
            <div v-if="csvDownload == true" class="d-flex flex-row text-body-2 pt-3">
                チェックボックスを選択後に表示されるCSVダウンロードボタンをクリックすると、 SDSデータをCSVダウンロードできます。
            </div>
            <div class="d-flex flex-row fill-height">
                <div class="col sds-list-table">
                    <v-simple-table class="table-content ">
                        <thead>
                            <tr>
                                <th v-if="selectable == true" class="text-left sds-list-checkbox">
                                    <v-checkbox @change="changeAllSdsCheckIndeterminate()"
                                        :indeterminate="allSdsCheckIndeterminate" v-model="allSdsCheck">
                                    </v-checkbox>
                                </th>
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
                            <tr v-for="item in safetyDataSheets" :key="item.id" @click="detailRow(item)">
                                <td v-if="selectable == true">
                                    <v-checkbox @change="checkRow(item)">
                                    </v-checkbox>
                                </td>
                                <td>
                                    <v-icon @click="viewSdsDetail(item)">mdi-file-document-outline</v-icon>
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
                    <PdfViewer ref="pdfViewer" v-if="selectedPdfDisplayOption != 'none'" :pdf="pdfBlob.data"
                        :fileName="pdfFileName">
                    </PdfViewer>
                </div>
            </div>
        </div>
        <v-navigation-drawer v-model="sdsDetailView" absolute right width="70%">
            <v-toolbar elevation="0">
                <v-btn icon @click="closeSdsDetail">
                    <v-icon>mdi-close</v-icon>
                </v-btn>
                <v-toolbar-title class="content-title">SDS詳細</v-toolbar-title>
                <v-btn icon>
                    <v-icon>mdi-chevron-left</v-icon>
                </v-btn>
                <v-btn icon>
                    <v-icon>mdi-chevron-right</v-icon>
                </v-btn>
                <v-spacer></v-spacer>
                <div>最終更新日時: 2022/6/25 16:52</div>
                <v-btn elevation="0" color="error" class="ml-3">削除</v-btn>
                <v-btn elevation="0" color="primary" class="ml-3">編集</v-btn>
            </v-toolbar>
            <v-divider></v-divider>

            <div v-if="sdsDetailItem" class="main-container d-flex flex-column pt-3 sds-detail-attach fill-height">
                <div class="d-flex flex-row align-center wrap-container pb-5">
                    <div class="content-subtitle">SDS名：{{sdsDetailItem.sdsName}}</div>
                    <v-spacer></v-spacer>
                    <div class="d-flex flex-row align-center text-center pdf-display-selector">
                        <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
                        <v-select class="custom-form-item overflow-visible" :items="pdfDisplayOptions" item-text="name"
                            item-value="value" v-model="selectedPdfDisplayDetailViewOption" hide-details dense outlined
                            label="">
                        </v-select>
                    </div>
                </div>
                <div class="wrap-container d-flex flex-row  ">
                    <div class="row">
                        <div class="col">
                            <template v-for="(detail, index) in sdsDetailItem.details">
                                <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
                                    <v-card-text>
                                        <div class="content-subtitle">{{detail.title}}</div>
                                    </v-card-text>
                                    <v-simple-table class=" pl-5 pr-5 pb-5">
                                        <tbody>
                                            <tr v-for="(item, index) in detail.items">
                                                <td class="content-item-title">
                                                    {{ item.title }}
                                                </td>
                                                <td>
                                                    {{ item.text }}
                                                </td>
                                            </tr>
                                        </tbody>
                                    </v-simple-table>
                                </v-card>
                            </template>
                        </div>
                        <div
                            v-bind:class="{'d-none': selectedPdfDisplayDetailViewOption ==='none', 'col-6': selectedPdfDisplayDetailViewOption ==='default', 'col-4': selectedPdfDisplayDetailViewOption === 'min', 'col-8': selectedPdfDisplayDetailViewOption === 'max'}">
                            <PdfViewer ref="pdfViewerDetailView" v-if="selectedPdfDisplayDetailViewOption != 'none'"
                                :pdf="pdfDetailBlob.data" :fileName="pdfDetailFileName">
                            </PdfViewer>
                        </div>
                    </div>
                </div>
            </div>
        </v-navigation-drawer>

        <v-bottom-sheet v-model="sdsSelectedBottomSheet" persistent hide-overlay
            content-class="sds-selected-bottom-sheet">
            <v-sheet class="sds-selected-bottom-sheet-child text-center">
                <div class="wrap-container d-flex align-center">
                    <div class="sds-selected-bottom-sheet-message">{{sdsSelectedBottomSheetCheckedSum}}件選択中</div>
                    <v-btn v-if="csvDownload == true" elevation="0" class="ml-3">CSVダウンロード</v-btn>
                    <v-btn elevation="0" class="ml-3">一括操作</v-btn>
                    <v-btn elevation="0" color="error" class="ml-3">削除</v-btn>
                </div>
            </v-sheet>
        </v-bottom-sheet>
    </v-main>
</template>

<script setup lang="ts">
import { ref, reactive, watch } from "vue";
import axios from 'axios';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';

const props = defineProps({
    selectable: {
        type: Boolean,
        default: false,
    },
    csvDownload: {
        type: Boolean,
        default: false,
    },
})

let allSdsCheck = ref<boolean>(false);
let allSdsCheckIndeterminate = ref<boolean>(false);
let sdsSelectedBottomSheet = ref<boolean>(false);
let sdsSelectedBottomSheetCheckedSum = ref<number>(0);

const checkRow = (item?: SafetyDataSheet) => {
    if (item) {
        item.check = !item.check;
    }
    sdsSelectedBottomSheetCheckedSum.value = safetyDataSheets.value.filter((row) => row.check === true).length;
    sdsSelectedBottomSheet.value = sdsSelectedBottomSheetCheckedSum.value > 0;
    allSdsCheck.value = sdsSelectedBottomSheetCheckedSum.value == safetyDataSheets.value.length;
    allSdsCheckIndeterminate.value = sdsSelectedBottomSheetCheckedSum.value > 0 && sdsSelectedBottomSheetCheckedSum.value < safetyDataSheets.value.length;
};

const changeAllSdsCheckIndeterminate = () => {
    console.log(allSdsCheck.value)
    if (allSdsCheck.value === true) {
        safetyDataSheets.value.forEach((row => row.check = true));
    }
}

let sdsDetailView = ref<boolean>(false);
let sdsDetailItem = ref<SafetyDataSheet>();

const viewSdsDetail = (item) => {
    selectedPdfDisplayOption.value = "none";
    sdsDetailView.value = true;
    sdsDetailItem.value = item;
    getDetailPdf(item.fileName);
}
const closeSdsDetail = (item) => {
    sdsDetailView.value = false;
    checkRow();
}

const pdfDisplayOptions: Array<Object> =
    [{ value: 'none', name: 'なし' },
    { value: 'default', name: '標準' },
    { value: 'max', name: '拡大' },
    { value: 'min', name: '縮小' }
    ];

// -------------
const pdfViewer = ref<InstanceType<typeof PdfViewer> | null>(null)

const selectedPdfDisplayOption = ref<string>('none');
watch(selectedPdfDisplayOption, (selectedPdfDisplayOption, prevObj) => {
    if (selectedPdfDisplayOption == 'max') {
        pdfViewer.value?.changePageScale("page-width");
    } else {
        pdfViewer.value?.changePageScale("page-fit");
    }
});

const pdfBlob = reactive({
    data: null
});

const pdfFileName = ref<string>();
const getPdf = (fileName?: string) => {
    if (fileName) {
        pdfFileName.value = fileName;
        axios({
            url: fileName, method: 'GET', responseType: 'arraybuffer',
        }).then((response) => pdfBlob.data = response.data);
    }
};
// -------------

// -------------
const pdfViewerDetailView = ref<InstanceType<typeof PdfViewer> | null>(null)
const selectedPdfDisplayDetailViewOption = ref<string>('none');
watch(selectedPdfDisplayDetailViewOption, (selectedPdfDisplayDetailViewOption, prevObj) => {
    if (selectedPdfDisplayDetailViewOption == 'max') {
        pdfViewerDetailView.value?.changePageScale("page-width");
    } else {
        pdfViewerDetailView.value?.changePageScale("page-fit");
    }
});
const pdfDetailBlob = reactive({
    data: null
});

const pdfDetailFileName = ref<string>();
const getDetailPdf = (fileName?: string) => {
    if (fileName) {
        pdfDetailFileName.value = fileName;
        axios({
            url: fileName, method: 'GET', responseType: 'arraybuffer',
        }).then((response) => pdfDetailBlob.data = response.data);
    }
};
// ----------------

const detailRow = (item: SafetyDataSheet) => getPdf(item.fileName);

interface SafetyDataSheet {
    check?: boolean,
    id: string;
    sdsName: string;
    pdfName: string;
    productName: string;
    companyName: string;
    updatedAt: number;
    fileName?: string;
    details?: Array<SafetyDataSheetDatail>;
}

interface SafetyDataSheetDatail {
    title: string;
    items?: Array<SafetyDataSheetDatailItem>;
}
interface SafetyDataSheetDatailItem {
    title: string;
    text: string;
}

let safetyDataSheets = ref<SafetyDataSheet[]>(
    [
        {
            id: 'id0001',
            sdsName: '5146846548465',
            pdfName: 'dagawie3ahrop',
            productName: '高純度アンモニアガス',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime(),
            fileName: '/sample_edit.pdf',
            details: [
                {
                    title: '1.化学物質等及び会社情報',
                    items: [
                        { title: '商品名・製品名', text: 'XXXXX商品' },
                        { title: '製造会社名', text: '◯◯◯◯◯会社' },
                        { title: '製造会社住所', text: 'じゅうしょ住所じゅうしょ' },
                        { title: '製造会社連絡先', text: '12345678901' }
                    ]
                },
                {
                    title: '2.危険有害性の要約',
                    items: [
                        { title: 'GHS分類', text: 'XXXXX' },
                        { title: 'GHSラベル', text: '◯◯◯◯◯' }
                    ]
                },
            ]
        },
        {
            id: 'id0002',
            sdsName: '6146821548465',
            pdfName: 'boimawrbd',
            productName: 'ポリクロロロビフェニル',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime() - 100000000000,
            fileName: '/sample2.pdf',
            details: [
                {
                    title: '1.化学物質等及び会社情報',
                    items: [
                        { title: '2商品名・製品名', text: '2XXXXX商品' },
                        { title: '2製造会社名', text: '2◯◯◯◯◯会社' },
                        { title: '2製造会社住所', text: '2じゅうしょ住所じゅうしょ' },
                        { title: '2製造会社連絡先', text: '92345678901' }
                    ]
                },
                {
                    title: '2.危険有害性の要約',
                    items: [
                        { title: '2GHS分類', text: 'XXXXX' },
                        { title: '2GHSラベル', text: '◯◯◯◯◯' }
                    ]
                },
            ]
        },
        {
            id: 'id0003',
            sdsName: '91068000018461',
            pdfName: 'wepojsdagmaorg',
            productName: 'PBC129とPBC8122の混合',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime() - 200000000000,
            fileName: '/sample_edit.pdf'
        },
        {
            id: 'id0004',
            sdsName: '70168815484622',
            pdfName: 'oe3hoir49',
            productName: 'PBC129とPBC8122の混合',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime() - 205000000000,
            fileName: '/sample2.pdf'
        },
        {
            id: 'id0005',
            sdsName: '10168295709465',
            pdfName: 'wepojsdagmaorg',
            productName: 'PBC129とPBC8122の混合',
            companyName: '◯◯◯株式会社',
            updatedAt: new Date().getTime() - 300000000000,
            fileName: '/sample_edit.pdf'
        }
    ]);

const formatDate = (dateTime: number): string => {
    return new Intl.DateTimeFormat('ja-JP', {
        year: 'numeric',
        month: 'numeric',
        day: 'numeric',
    }).format(new Date(dateTime));
};

const overageWarning = (updatedAt: number): string => {
    return new Date().getTime() - updatedAt > 157680000 * 1000 ? '5年経過' : '';
};
</script>


