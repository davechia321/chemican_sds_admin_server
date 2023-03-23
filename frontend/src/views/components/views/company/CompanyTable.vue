<template>
  <v-simple-table class="table-content" dense>
    <tbody>
      <tr>
        <td><b>会社名</b></td>
        <td>
          {{ companyName }}
        </td>
      </tr>

      <tr style="background-color: #f7f8f9">
        <td><b>お客様氏名</b></td>
        <td>
          {{ userName }}
        </td>
      </tr>

      <tr>
        <td><b>メールアドレス</b><br />請求書や領収書などの連絡先</td>
        <td>
          {{ email }}
        </td>
      </tr>

      <tr style="background-color: #f7f8f9">
        <td><b>連絡先</b></td>
        <td>
          {{ phone }}
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
const props = defineProps({
  companyName: {
    type: String,
    required: true,
  },
  userName: {
    type: String,
    required: true,
  },
  email: {
    type: String,
    required: true,
  },
  phone: {
    type: String,
    required: true,
  },
});
</script>
