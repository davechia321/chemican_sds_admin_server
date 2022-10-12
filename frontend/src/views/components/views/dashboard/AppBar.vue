<template>
    <v-app-bar flat class="top-bar wrap-container">

        <div class="d-flex justify-start align-center">
            <div class="pr-md-9">
                <!-- TODO SVGに余白がある気がする。余白削除すればもう少し大きく表示できそうな気がする。-->
                <img height="193" src="/img/logo_h.svg" />
            </div>
            <v-tabs class="top-menu-tabs" color="#057857">
                <v-tab to="/dashboard/sds-list">SDS一覧</v-tab>
                <v-tab to="/dashboard/processing-sds">処理中SDS
                    <v-chip class="tips">1756</v-chip>
                </v-tab>
                <v-tab>データダウンロード</v-tab>
                <v-tab>SDS登録</v-tab>
                <v-tab>使い方ガイド</v-tab>
                <v-tab class="v-tab-end">ヘルプ</v-tab>
            </v-tabs>

        </div>

        <v-spacer></v-spacer>

        <v-btn icon>
            <v-badge dot overlap class="bell-dot">
                <v-icon>mdi-bell-outline</v-icon>
            </v-badge>
        </v-btn>

        <v-btn icon>
            <v-icon>mdi-cog-outline</v-icon>
        </v-btn>

    </v-app-bar>

</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

@Component
export default class AppBar extends Vue { }
</script>
