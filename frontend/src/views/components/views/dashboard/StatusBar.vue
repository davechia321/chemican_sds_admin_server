<template>
    <div class="">
        <div class="status-bar wrap-container d-flex align-center">
            <v-chip  label class="status"><span class="accent-font">ライトプラン</span>を利用中</v-chip>
            <v-spacer></v-spacer>
            <v-chip label class="status">登録SDS件数<span class="pl-3 accent-font">515/1,000件</span></v-chip>
        </div>

        <div class="global-message-container wrap-container d-flex align-center">
            <div>2022/6/5 システムメンテナンスのお知らせ</div>
        </div>
    </div>
</template>



<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

@Component
export default class StatusBar extends Vue {

}
</script>
        
    