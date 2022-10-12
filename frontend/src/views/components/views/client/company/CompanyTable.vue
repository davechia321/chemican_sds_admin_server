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

<script lang="ts">
import { Component, Vue, Prop } from 'vue-property-decorator';

@Component
export default class CompanyTable extends Vue {
  @Prop({ type: String, required: true })
  public companyName!: string;

  @Prop({ type: String, required: true })
  public userName!: string;

  @Prop({ type: String, required: true })
  public email!: string;

  @Prop({ type: String, required: true })
  public phone!: string;
}
</script>
