<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          アカウント登録完了しました！<br />
          お手数ですが、<router-link :to="{ name: 'login' }"
            >ログイン画面</router-link
          >より、ログインしてください。<br />
          5秒後に自動的にログイン画面に遷移します。
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import router from '@/router';
import { store } from '@/store/index';
import { dispatchActivateUser } from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';
import { onMounted } from 'vue';

const checkToken = () => {
  const token = router.currentRoute.query.token as string;
  if (!token) {
    commitAddNotification(store, {
      content: '必要なトークンがセットされていません。',
      color: 'error',
    });

    router.push({ name: 'top' });
  } else {
    return token;
  }
};

const submit = async (token: string): Promise<void> => {
  await dispatchActivateUser(store, {
    token: token,
  });
};

onMounted(async (): Promise<void> => {
  const token = checkToken();
  if (token) {
    await submit(token);
    setTimeout(function () {
      router.push({ name: 'login' });
    }, 5 * 1000);
  }
});
</script>
