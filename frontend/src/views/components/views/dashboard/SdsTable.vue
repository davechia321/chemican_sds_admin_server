<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(item, index) in data">
        <td class="content-item-title col-4">
          {{ item.title }}
        </td>
        <td>
          <div v-if="item.type === 'text'">
            <div
              v-if="sdsDetailViewEditable == false"
              class="d-flex flex-row align-center mb-3 mt-3"
            >
              <div>{{ item.text }}</div>
            </div>
            <div v-else>
              <div class="d-flex flex-row align-center mb-1 mt-1">
                <v-text-field
                  class="custom-form-item"
                  single-line
                  outlined
                  hide-details
                  dense
                  autocomplete="off"
                  v-model="item.text"
                  clear-icon="mdi-close"
                  clearable
                  type="text"
                  @click:clear="item.text = ''"
                ></v-text-field>
              </div>
            </div>
          </div>
          <div v-if="item.type === 'label'">
            <div
              v-if="sdsDetailViewEditable == false"
              class="d-flex flex-row align-center mb-3 mt-3"
            >
              <img style="max-width: 120px" :src="item.text" />
            </div>
            <div v-else class="d-flex flex-row align-center mb-1 mt-1">
              <img style="max-width: 120px" :src="item.text" />
              <v-btn
                v-if="item.text"
                elevation="0"
                color="error"
                class="ml-3"
                @click="item.text = ''"
                >削除</v-btn
              >
              <v-btn
                elevation="0"
                color="primary"
                class="ml-3"
                @click="selectSdsDetailUpdateImage(item)"
                >ファイルを選択して画像を変更</v-btn
              >
              <input
                ref="imageUploader"
                class="d-none"
                type="file"
                accept="image/*"
                @change="onImageFileChanged"
              />
            </div>
          </div>
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { ref, PropType } from 'vue';

export interface SdsData {
  check?: boolean;
  id: string;
  sdsName: string;
  pdfName: string;
  productName: string;
  companyName: string;
  updatedAt: string;
  fileName?: string;
  details?: Array<SdsDataDatail>;
}

export interface SdsDataDatail {
  title: string;
  items?: Array<SdsDataDatailItem>;
}
export interface SdsDataDatailItem {
  type: string;
  title: string;
  text: string;
}

const props = defineProps({
  data: {
    type: Object as PropType<Array<SdsDataDatailItem>>,
    default: [
      {
        title: '1.化学物質等及び会社情報',
        items: [
          { type: 'text', title: '商品名・製品名', text: 'XXXXX商品' },
          { type: 'text', title: '製造会社名', text: '◯◯◯◯◯会社' },
          {
            type: 'text',
            title: '製造会社住所',
            text: 'じゅうしょ住所じゅうしょ',
          },
          {
            type: 'label',
            title: 'GHSラベル',
            text: 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAABHNCSVQICAgIfAhkiAAAAAlwSFlzAAAApgAAAKYB3X3/OAAAABl0RVh0U29mdHdhcmUAd3d3Lmlua3NjYXBlLm9yZ5vuPBoAAANCSURBVEiJtZZPbBtFFMZ/M7ubXdtdb1xSFyeilBapySVU8h8OoFaooFSqiihIVIpQBKci6KEg9Q6H9kovIHoCIVQJJCKE1ENFjnAgcaSGC6rEnxBwA04Tx43t2FnvDAfjkNibxgHxnWb2e/u992bee7tCa00YFsffekFY+nUzFtjW0LrvjRXrCDIAaPLlW0nHL0SsZtVoaF98mLrx3pdhOqLtYPHChahZcYYO7KvPFxvRl5XPp1sN3adWiD1ZAqD6XYK1b/dvE5IWryTt2udLFedwc1+9kLp+vbbpoDh+6TklxBeAi9TL0taeWpdmZzQDry0AcO+jQ12RyohqqoYoo8RDwJrU+qXkjWtfi8Xxt58BdQuwQs9qC/afLwCw8tnQbqYAPsgxE1S6F3EAIXux2oQFKm0ihMsOF71dHYx+f3NND68ghCu1YIoePPQN1pGRABkJ6Bus96CutRZMydTl+TvuiRW1m3n0eDl0vRPcEysqdXn+jsQPsrHMquGeXEaY4Yk4wxWcY5V/9scqOMOVUFthatyTy8QyqwZ+kDURKoMWxNKr2EeqVKcTNOajqKoBgOE28U4tdQl5p5bwCw7BWquaZSzAPlwjlithJtp3pTImSqQRrb2Z8PHGigD4RZuNX6JYj6wj7O4TFLbCO/Mn/m8R+h6rYSUb3ekokRY6f/YukArN979jcW+V/S8g0eT/N3VN3kTqWbQ428m9/8k0P/1aIhF36PccEl6EhOcAUCrXKZXXWS3XKd2vc/TRBG9O5ELC17MmWubD2nKhUKZa26Ba2+D3P+4/MNCFwg59oWVeYhkzgN/JDR8deKBoD7Y+ljEjGZ0sosXVTvbc6RHirr2reNy1OXd6pJsQ+gqjk8VWFYmHrwBzW/n+uMPFiRwHB2I7ih8ciHFxIkd/3Omk5tCDV1t+2nNu5sxxpDFNx+huNhVT3/zMDz8usXC3ddaHBj1GHj/As08fwTS7Kt1HBTmyN29vdwAw+/wbwLVOJ3uAD1wi/dUH7Qei66PfyuRj4Ik9is+hglfbkbfR3cnZm7chlUWLdwmprtCohX4HUtlOcQjLYCu+fzGJH2QRKvP3UNz8bWk1qMxjGTOMThZ3kvgLI5AzFfo379UAAAAASUVORK5CYII=',
          },
        ],
      },
      {
        title: '2.危険有害性の要約',
        items: [
          { type: 'text', title: 'GHS分類', text: 'XXXXX' },
          { type: 'text', title: 'GHSラベル', text: '◯◯◯◯◯' },
          { type: 'text', title: 'GHSラベル', text: '◯◯◯◯◯' },
        ],
      },
    ],
  },
});

const imageUploader = ref<InstanceType<any>>();
const sdsDetailViewEditable = ref<boolean>(false);
let imageEditItem: SdsDataDatailItem;

const selectSdsDetailUpdateImage = (item: SdsDataDatailItem) => {
  imageEditItem = item;
  imageUploader.value[0].click();
};

const toBase64 = (file: Blob) =>
  new Promise<string>((resolve, reject) => {
    const reader = new FileReader();
    reader.readAsDataURL(file);

    reader.addEventListener('load', () => {
      const { result } = reader;
      if (typeof result !== 'string')
        throw TypeError('Reader did not return string.');
      resolve(result);
    });
    reader.onerror = (error) => reject(error);
  });

const onImageFileChanged = (event) => {
  if (event.target.files && event.target.files[0]) {
    let base64Promise: Promise<string> = toBase64(event.target.files[0]);
    base64Promise.then((base64Image) => (imageEditItem.text = base64Image));
  }
};
