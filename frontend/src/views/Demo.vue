<template>
  <v-content>
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="10">
              <BaseFormCard header="Try Chemican SDS-OCR" class="mb-10">
                <template v-slot:content>
                  <v-card-text>
                    <DemoForm
                      :file.sync="file"
                      :isValidForm.sync="isValidForm"
                    />
                    <v-alert
                      outlined
                      v-if="isLoading"
                      type="info"
                      class="mt-4"
                      color="primary"
                    >
                      It takes a few minutes to complete analysis. Please wait
                      on this page.
                    </v-alert>
                  </v-card-text>
                </template>
                <template v-slot:action>
                  <v-card-actions>
                    <BaseButtonSubmit
                      class="px-2 mb-4"
                      text="Scan sds file"
                      @click="submit"
                      :disabled="!isValidForm"
                      :isLoading="isLoading"
                    />
                  </v-card-actions>
                </template>
              </BaseFormCard>
            </v-col>
          </v-row>
        </v-flex>
      </v-layout>
    </v-container>
  </v-content>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { DemoRequestBody } from '@/interfaces/api/file';
import { dispatchPostDemo } from '@/store/main/actions';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/components/base/BaseButtonText.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import DemoForm from '@/views/components/views/demo/DemoForm.vue';

@Component({
  components: {
    DemoForm,
    BaseFormCard,
    BaseButtonSubmit,
    BaseButtonText,
  },
})
export default class Login extends Vue {
  public isValidForm: boolean = false;
  public isLoading: boolean = false;
  public file: File | null = null;

  async submit(): Promise<void> {
    this.isLoading = true;
    try {
      if (this.file) {
        const data: DemoRequestBody = {
          file: this.file,
        };
        const res = await dispatchPostDemo(this.$store, { payload: data });
        if (res) {
          let csvContent = '';

          let rowData = `Label,Text,Section`;
          csvContent += rowData + '\r\n';

          // @ts-ignore
          res.data.data.forEach((row) => {
            let rowData = `"${row.label}","${row.text}","${
              row?.section ?? ''
            }"`;
            csvContent += rowData + '\r\n';
          });
          var blob = new Blob([csvContent], { type: 'text/csv' }); //配列に上記の文字列(str)を設定
          var link = document.createElement('a');
          link.href = URL.createObjectURL(blob);
          link.download = `${this.file.name.split('.')[0]}.csv`;
          link.click();
        }
      }
    } catch (e) {
      console.log(e);
    } finally {
      this.isLoading = false;
    }
  }
}
</script>

<style></style>
