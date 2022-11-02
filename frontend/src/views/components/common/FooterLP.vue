<template>
  <v-footer padless>
    <v-card
      flat
      tile
      width="100%"
      style="background-color: #f6f9ff"
      class="pt-10"
    >
      <v-container>
        <v-row width="100%" no-gutters justify="center" class="mb-10">
          <v-col cols="5" sm="3">
            <div class="text-body2 font-weight-bold mb-3">会社概要</div>
            <router-link to="#" style="text-decoration: none; color: #4b5768">
              <div class="text-body2 mb-3">運営会社</div>
            </router-link>
          </v-col>
          <v-col cols="5" sm="3">
            <div class="text-body2 font-weight-bold mb-3">サービス紹介</div>
            <router-link
              to="/#top_feature"
              style="text-decoration: none; color: #4b5768"
            >
              <div class="text-body2 mb-3">特徴</div>
            </router-link>
            <router-link
              to="/#top_price"
              style="text-decoration: none; color: #4b5768"
            >
              <div class="text-body2 mb-3">料金</div>
            </router-link>
            <router-link to="#" style="text-decoration: none; color: #4b5768">
              <div class="text-body2 mb-3">リリースノート</div>
            </router-link>
          </v-col>
          <v-col cols="5" sm="3"
            ><div class="text-body2 mb-3 font-weight-bold">
              導入活用サポート
            </div>
            <router-link to="#" style="text-decoration: none; color: #4b5768">
              <div class="text-body2 mb-3">よくある質問</div>
            </router-link>
            <router-link
              to="/inquiry"
              style="text-decoration: none; color: #4b5768"
            >
              <div class="text-body2 mb-3">資料ダウンロード</div>
            </router-link>
            <router-link to="#" style="text-decoration: none; color: #4b5768">
              <div class="text-body2 mb-3">セミナー</div>
            </router-link>
            <router-link to="#" style="text-decoration: none; color: #4b5768">
              <div class="text-body2 mb-3">お問い合わせ</div>
            </router-link>
          </v-col>
          <v-col cols="5" sm="3">
            <div class="text-body2 mb-3 font-weight-bold">ヘルプ</div>
            <router-link
              to="/terms"
              style="text-decoration: none; color: #4b5768"
            >
              <div class="text-body2 mb-3">利用規約</div>
            </router-link>
            <router-link
              to="/privacypolicy"
              style="text-decoration: none; color: #4b5768"
            >
              <div class="text-body2 mb-3">個人情報保護方針</div>
            </router-link>
          </v-col>
        </v-row>

        <v-divider />

        <v-card-text class="text-center" style="color: #4b5768">
          © Good Moneyger, Inc. All Rights Reserved
        </v-card-text>
      </v-container>
    </v-card>
  </v-footer>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';

@Component({
  components: {
    BaseButtonSubmit,
  },
})
export default class Login extends Vue {
  public icons = [
    'mdi-facebook',
    'mdi-twitter',
    'mdi-linkedin',
    'mdi-instagram',
  ];
}
</script>

<style></style>
