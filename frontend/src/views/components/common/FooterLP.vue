<template>
  <footer class="footer" :class="{ 'not-top': isNotTop }">
    <div class="footer--wrap">
      <div class="footer--main">
        <div class="footer--about">
          <router-link to="/" class="footer--logo"
            ><img
              src="/img/top/logo_white.min.svg"
              alt="ケミカン - SDSを正確にデータ化"
              width="177"
              height="52"
          /></router-link>
          <p class="footer--about--read">
            化学物質管理の第一歩はSDS管理から<br />ケミカンならSDSを正確にデータ化できます
          </p>
        </div>

        <div class="footer--navi">
          <ul>
            <li><router-link to="/">ケミカンとは</router-link></li>
            <li>
              <router-link :to="{ name: 'top', hash: '#s03' }"
                >機能</router-link
              >
            </li>
            <li>
              <router-link :to="{ name: 'top', hash: '#s05' }"
                >料金</router-link
              >
            </li>
          </ul>
          <ul>
            <li>
              <router-link to="/signup">無料トライアル</router-link>
            </li>
            <li>
              <router-link to="/inquiry">資料ダウンロード</router-link>
            </li>
            <li>
              <router-link to="/login">ログイン</router-link>
            </li>
          </ul>
          <ul>
            <li>
              <a href="https://goodmoneyger.com/" target="_blank">運営会社</a>
            </li>
            <li>
              <a
                href="https://goodmoneyger.zendesk.com/hc/ja/requests/new"
                target="_blank"
                >お問い合わせ</a
              >
            </li>
            <li>
              <a
                href="https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/view?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton"
                target="_blank"
                >使い方ガイド</a
              >
            </li>
          </ul>
        </div>
      </div>

      <p class="footer--copy">&copy; Chemican, Inc. All Rights Reserved</p>
    </div>
    <div class="bg-circle footer--bg1"></div>
  </footer>
</template>

<script>
export default {
  data() {
    return {
      isNotTop: false,
    };
  },
  watch: {
    '$route.path': function (newPath) {
      this.isNotTop = newPath !== '/';
    },
  },
  created() {
    this.isNotTop = this.$route.path !== '/';
  },
};
</script>

<style>
.not-top {
  background-color: #fff !important;
}
</style>
