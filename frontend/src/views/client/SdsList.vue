<template>
    <div class="d-flex flex-column pt-5 col-12">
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
                <v-select class="custom-form-item " :value="'なし'" :items="['なし', '標準', '縮小']" hide-details dense
                    outlined label=""></v-select>
            </div>
        </div>
        <div class="d-flex flex-column">
            <v-simple-table class="table-content">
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
    </div>
</template>
  
<script setup lang="ts">
import NotificationsManager from '@/components/NotificationsManager.vue';

interface SafetyDataSheet {
    id: string;
    pdfName: string;
    productName: string;
    companyName: string;
    updatedAt: number;
}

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
        
    