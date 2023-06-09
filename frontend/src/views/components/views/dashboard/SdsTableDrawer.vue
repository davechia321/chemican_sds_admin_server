<template>
  <v-navigation-drawer
    :value="showSdsDetailView"
    absolute
    right
    :width="width"
    permanent
  >
    <v-progress-linear
      v-if="isLoadingSds"
      indeterminate
      color="primary"
      height="10"
    />
    <v-overlay :value="isLoadingSds">
      <div class="text-center text-h4 white--text">
        データを読み込んでいます
      </div>
    </v-overlay>
    <v-toolbar elevation="0">
      <v-btn icon @click="updatePdf(''), closeSdsDetail()">
        <v-icon>mdi-close</v-icon>
      </v-btn>
      <v-toolbar-title class="content-title">
        <span v-if="isEditing">SDS編集</span>
        <span v-else>SDS詳細</span>
      </v-toolbar-title>
      <v-btn icon :disabled="!hasPrevSds" @click="updatePdf(''), showPrevSds()">
        <v-icon>mdi-chevron-left</v-icon>
      </v-btn>
      <v-btn icon :disabled="!hasNextSds" @click="updatePdf(''), showNextSds()">
        <v-icon>mdi-chevron-right</v-icon>
      </v-btn>
      <v-spacer></v-spacer>
      <div>最終更新日時: {{ lastUpdatedAt }}</div>
      <div v-if="isEditing">
        <v-btn elevation="0" color="error" class="ml-3" @click="cancelEdit"
          >キャンセル</v-btn
        >
        <v-btn
          elevation="0"
          color="primary"
          class="ml-3"
          @click="updatePdf(''), updateCompanySds(), endEdit()"
          >保存</v-btn
        >
      </div>
      <div v-else>
        <v-dialog v-model="dialog" width="500">
          <template v-slot:activator="{ on, attrs }">
            <v-btn
              elevation="0"
              color="error"
              class="ml-3"
              v-bind="attrs"
              v-on="on"
              >削除</v-btn
            >
          </template>
          <BaseFormCard header="表示中のSDSを削除しますか?">
            <template v-slot:content>
              <v-card-text class="mt-2">
                「実行する」をクリックすると、表示しているSDSファイルが削除されます。操作は取り消すことはできません。
              </v-card-text>
            </template>
            <template v-slot:action>
              <BaseCardAction
                isDeletable
                valid
                @delete="
                  updatePdf(''),
                    closeModal(),
                    deleteCompanySds(),
                    closeSdsDetail()
                "
                @deactivate="updatePdf(''), closeModal()"
              />
            </template>
          </BaseFormCard>
        </v-dialog>
        <v-btn elevation="0" color="primary" class="ml-3" @click="startEdit">
          編集
        </v-btn>
      </div>
    </v-toolbar>
    <v-divider></v-divider>

    <div
      class="main-container d-flex flex-column pt-3 sds-detail-attach fill-height"
    >
      <div class="d-flex flex-row align-center wrap-container pb-5">
        <div class="content-subtitle">SDS名：{{ fileName }}</div>
        <v-spacer></v-spacer>
        <div
          class="d-flex flex-row align-center text-center pdf-display-selector"
          v-if="pdf != ''"
        >
          <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
          <v-select
            :disabled="isEditing"
            class="custom-form-item overflow-visible"
            :items="pdfDisplayOptions"
            item-text="name"
            item-value="value"
            v-model="selectedPdfDisplayDetailViewOption"
            hide-details
            dense
            outlined
            label=""
          >
          </v-select>
        </div>
      </div>
      <div class="wrap-container d-flex flex-row">
        <div class="row">
          <div
            v-bind:class="{
              'col-6': selectedPdfDisplayDetailViewOption === 'default',
              'col-8': selectedPdfDisplayDetailViewOption === 'min',
              'col-4': selectedPdfDisplayDetailViewOption === 'max',
              'col-12': selectedPdfDisplayDetailViewOption === 'none',
            }"
          >
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">0. 基礎情報</div>
              </v-card-text>
              <SdsTableSection0
                :createdAt="createdAt"
                :publishedAt="publishedAt"
                :revisedAt="revisedAt"
                :statusId="statusId"
                :note="note"
                :isEditing="isEditing"
                :productFormItems="productFormItems"
                :statusList="statusList"
                :productIndex.sync="productIndex"
                :products="products"
                @update:publishedAt="updatePublishedAt"
                @update:revisedAt="updateRevisedAt"
                @update:statusId="updateStatusId"
                @update:note="updateNote"
                @update:products="updateProducts"
                @update:productFormItems="updateProductFormItems"
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">
                  1. 化学品及び会社情報(製造者)
                </div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection1Manufacturer
                v-for="(manufacturer, index) in products[productIndex]
                  ?.sds_section1_manufacturers ?? []"
                :manufacturer="manufacturer"
                @update:manufacturer="
                  updateSection1Manufacturers($event, index)
                "
                @deleteData="deleteSection1Manufacturer(index)"
                :isEditing="isEditing"
                :length="
                  products[productIndex].sds_section1_manufacturers.length
                "
                :isValid.sync="
                  isValidSection1Manufacturers[productIndex][index]
                "
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  v-if="isEditing && products.length"
                  x-small
                  @click="addSection1Manufacturer"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">
                  1. 化学品及び会社情報(輸入者・販売者)
                </div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection1Importer
                v-for="(importer, index) in products[productIndex]
                  ?.sds_section1_importers ?? []"
                :importer="importer"
                @update:importer="updateSection1Importers($event, index)"
                @deleteData="deleteSection1Importer(index)"
                :isEditing="isEditing"
                :length="products[productIndex].sds_section1_importers.length"
                :isValid.sync="isValidSection1Importers[productIndex][index]"
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  v-if="isEditing && products.length"
                  x-small
                  @click="addSection1Importer"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">2. 危険有害性の要約</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection2Ghs
                :isValid.sync="isValidSection2Ghs[productIndex]"
                :isEditing="isEditing"
                v-if="!!products[productIndex]"
                :sdsSection2Ghs="products[productIndex].sds_section2_ghs"
                :reproductiveToxicities="
                  products[productIndex]
                    .sds_section2_ghs_reproductive_toxicities
                "
                :specificTargetOrganToxicitySingleExposures="
                  products[productIndex]
                    .sds_section2_ghs_toxicity_single_exposures
                "
                :specificTargetOrganToxicityRepeatedExposures="
                  products[productIndex]
                    .sds_section2_ghs_toxicity_repeated_exposures
                "
                @update:sdsSection2Ghs="updateSection2Ghs"
                @update:reproductiveToxicities="updateReproductiveToxicities"
                @update:specificTargetOrganToxicitySingleExposures="
                  updateSpecificTargetOrganToxicitySingleExposures
                "
                @update:specificTargetOrganToxicityRepeatedExposures="
                  updateSpecificTargetOrganToxicityRepeatedExposures
                "
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">2. GHSラベル</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection2Label
                v-if="products.length"
                :isValid.sync="isValidSection2Label[productIndex]"
                :sdsSection2Label="products[productIndex].sds_section2_label"
                @update:sdsSection2Label="updateSection2Label"
                :isEditing="isEditing"
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">3. 組成及び成分情報</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection3
                :isValid.sync="isValidSection3[productIndex][index]"
                v-for="(section3, index) in products[productIndex]
                  ?.sds_section3_list ?? []"
                :data="section3"
                :isEditing="isEditing"
                :length="products[productIndex].sds_section3_list.length"
                :materialFormItems="materialFormItems"
                :casFormItems="casFormItems"
                @update:materialFormItems="updateMaterialFormItems"
                @update:casFormItems="updateCasFormItems"
                @update:data="updateSection3($event, index)"
                @deleteData="deleteSection3(index)"
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  v-if="isEditing && products.length"
                  x-small
                  @click="addSection3"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>

            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">8. 曝露限界値</div>
              </v-card-text>
              <div class="mx-auto mb-5 ml-5">
                <div class="text-subtitle-1">皮膚の保護具</div>
                <SdsTableSection8
                  :isValid.sync="isValidSection8[index]"
                  v-for="(section8, index) in sdsSection8List"
                  :section8="section8"
                  :isEditing="isEditing"
                  @deleteData="deleteSection8(index)"
                  @update:section8="updateSection8($event, index)"
                />
                <div class="d-flex justify-center">
                  <v-btn
                    fab
                    color="primary"
                    v-if="isEditing"
                    x-small
                    @click="addSection8"
                  >
                    <v-icon> mdi-plus </v-icon>
                  </v-btn>
                </div>
              </div>

              <!-- Section8ACGIH -->
              <div elevation="0" class="mx-auto mb-5 ml-5">
                <div class="text-subtitle-1">ACGIH・ACGIH OEL</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
                <SdsTableSection8ACGIH
                  :isValid.sync="isValidSection8ACGIH[productIndex][index]"
                  v-for="(section8, index) in products[productIndex]
                    ?.sds_section8_acgih_list ?? []"
                  :section8ACGIH="section8"
                  :isEditing="isEditing"
                  :materialFormItems="materialFormItems"
                  :casFormItems="casFormItems"
                  @deleteData="deleteSection8ACGIH(index)"
                  @update:section8ACGIH="updateSection8ACGIH($event, index)"
                  @update:materialFormItems="updateMaterialFormItems"
                  @update:casFormItems="updateCasFormItems"
                />
                <div class="d-flex justify-center">
                  <v-btn
                    fab
                    color="primary"
                    v-if="isEditing && products.length"
                    x-small
                    @click="addSection8ACGIH"
                  >
                    <v-icon> mdi-plus </v-icon>
                  </v-btn>
                </div>
              </div>

              <!-- Section8JSOH -->
              <div elevation="0" class="mx-auto mb-5 ml-5">
                <div class="text-subtitle-1">日本産業衛生学会（産衛学会）</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
                <SdsTableSection8JSOH
                  :isValid.sync="isValidSection8JSOH[productIndex][index]"
                  v-for="(section8, index) in products[productIndex]
                    ?.sds_section8_jsoh_list ?? []"
                  :section8JSOH="section8"
                  :isEditing="isEditing"
                  :materialFormItems="materialFormItems"
                  :casFormItems="casFormItems"
                  @deleteData="deleteSection8JSOH(index)"
                  @update:section8JSOH="updateSection8JSOH($event, index)"
                  @update:materialFormItems="updateMaterialFormItems"
                  @update:casFormItems="updateCasFormItems"
                />
                <div class="d-flex justify-center">
                  <v-btn
                    fab
                    color="primary"
                    v-if="isEditing && products.length"
                    x-small
                    @click="addSection8JSOH"
                  >
                    <v-icon> mdi-plus </v-icon>
                  </v-btn>
                </div>
              </div>
              <div elevation="0" tile class="mx-auto mb-5 ml-5">
                <div class="text-subtitle-1">DNEL・DMEL</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
                <SdsTableSection8DNELDMEL
                  :isValid.sync="isValidSection8DNELDMEL[productIndex][index]"
                  v-for="(section8, index) in products[productIndex]
                    ?.sds_section8_dnel_dmel_list ?? []"
                  :section8DNELDMEL="section8"
                  :isEditing="isEditing"
                  :materialFormItems="materialFormItems"
                  :casFormItems="casFormItems"
                  @deleteData="deleteSection8DNELDMEL(index)"
                  @update:section8DNELDMEL="
                    updateSection8DNELDMEL($event, index)
                  "
                  @update:materialFormItems="updateMaterialFormItems"
                  @update:casFormItems="updateCasFormItems"
                />
                <div class="d-flex justify-center">
                  <v-btn
                    fab
                    color="primary"
                    v-if="isEditing && products.length"
                    x-small
                    @click="addSection8DNELDMEL"
                  >
                    <v-icon> mdi-plus </v-icon>
                  </v-btn>
                </div>
              </div>
            </v-card>

            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">9. 物理的及び化学的性質</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection9
                v-for="(section9, index) in products[productIndex]
                  ?.sds_section9_list ?? []"
                :isValid.sync="isValidSection9[productIndex][index]"
                :data="section9"
                :isEditing="isEditing"
                :length="products[productIndex].sds_section9_list.length"
                @update:data="updateSection9($event, index)"
                @deleteData="deleteSection9(index)"
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  v-if="isEditing && products.length"
                  x-small
                  @click="addSection9"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>

            <!-- Section14 -->
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">14. 輸送上の注意</div>
              </v-card-text>
              <SdsTableSection14
                :isValid.sync="isValidSection14"
                :isEditing="isEditing"
                :unNumber="unNumber"
                @update:unNumber="updateUnNumber"
              />
            </v-card>

            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">15. 適用法令</div>
              </v-card-text>

              <!-- Section15 -->
              <div elevation="0" class="mx-auto mb-5 ml-5">
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
                <div class="font-weight-bold ml-3">該当</div>
                <SdsTableSection15
                  :isValid.sync="isValidSection15[productIndex][index]"
                  v-for="(section15, index) in getFilteredSection15List(true)"
                  :section15="section15"
                  :isEditing="isEditing"
                  :materialFormItems="materialFormItems"
                  :casFormItems="casFormItems"
                  @deleteData="deleteSection15(index, true)"
                  @update:section15="updateSection15($event, index)"
                  @update:materialFormItems="updateMaterialFormItems"
                  @update:casFormItems="updateCasFormItems"
                />
                <div class="d-flex justify-center">
                  <v-btn
                    color="primary"
                    v-if="isEditing && products.length"
                    @click="addSection15(true)"
                  >
                    <v-icon> mdi-plus </v-icon>該当を追加
                  </v-btn>
                </div>
                <div class="font-weight-bold ml-3">非該当</div>
                <SdsTableSection15
                  :isValid.sync="isValidSection15[productIndex][index]"
                  v-for="(section15, index) in getFilteredSection15List(false)"
                  :section15="section15"
                  :isEditing="isEditing"
                  :materialFormItems="materialFormItems"
                  :casFormItems="casFormItems"
                  @deleteData="deleteSection15(index, false)"
                  @update:section15="updateSection15($event, index)"
                  @update:materialFormItems="updateMaterialFormItems"
                  @update:casFormItems="updateCasFormItems"
                />
                <div class="d-flex justify-center">
                  <v-btn
                    color="primary"
                    v-if="isEditing && products.length"
                    @click="addSection15(false)"
                  >
                    <v-icon> mdi-plus </v-icon> 非該当を追加
                  </v-btn>
                </div>
              </div>
            </v-card>
          </div>
          <div
            v-bind:class="{
              'col-6': selectedPdfDisplayDetailViewOption === 'default',
              'col-4': selectedPdfDisplayDetailViewOption === 'min',
              'col-8': selectedPdfDisplayDetailViewOption === 'max',
              'd-none': selectedPdfDisplayDetailViewOption === 'none',
            }"
          >
            <PdfViewer
              v-if="selectedPdfDisplayDetailViewOption != 'none'"
              :fileName="props.fileName"
              :pdf="pdf"
              :pdpageScalefApp="pdpageScalefApp"
            >
            </PdfViewer>
          </div>
        </div>
      </div>
    </div>
  </v-navigation-drawer>
</template>

<script setup lang="ts">
import { FormItem } from '@/interfaces/lib/model';
import { pdfDisplayOptions } from '@/lib/formItem';
import { formatToDateTime } from '@/lib/formatter';
import BaseCardAction from '@/views/components/base/BaseCardAction.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableSection0 from '@/views/components/views/dashboard/SdsTableSection0.vue';
import SdsTableSection14 from '@/views/components/views/dashboard/SdsTableSection14.vue';
import SdsTableSection15, {
  SdsSection15,
} from '@/views/components/views/dashboard/SdsTableSection15.vue';
import SdsTableSection1Importer, {
  SdsSection1Importer,
} from '@/views/components/views/dashboard/SdsTableSection1Importer.vue';
import SdsTableSection1Manufacturer, {
  SdsSection1Manufacturer,
} from '@/views/components/views/dashboard/SdsTableSection1Manufacturer.vue';
import SdsTableSection2Ghs, {
  ReproductiveToxicity,
  SdsSection2Ghs,
  ToxicityRepeatedExposure,
  ToxicitySingleExposure,
} from '@/views/components/views/dashboard/SdsTableSection2GHS.vue';
import SdsTableSection2Label, {
  SdsSection2Label,
} from '@/views/components/views/dashboard/SdsTableSection2Label.vue';
import SdsTableSection3, {
  SdsSection3,
} from '@/views/components/views/dashboard/SdsTableSection3.vue';
import SdsTableSection8, {
  SdsSection8,
} from '@/views/components/views/dashboard/SdsTableSection8.vue';
import SdsTableSection8ACGIH, {
  SdsSection8ACGIH,
} from '@/views/components/views/dashboard/SdsTableSection8ACGIH.vue';
import SdsTableSection8DNELDMEL, {
  SdsSection8DNELDMEL,
} from '@/views/components/views/dashboard/SdsTableSection8DNELDMEL.vue';
import SdsTableSection8JSOH, {
  SdsSection8JSOH,
} from '@/views/components/views/dashboard/SdsTableSection8JSOH.vue';
import SdsTableSection9, {
  SdsSection9,
} from '@/views/components/views/dashboard/SdsTableSection9.vue';
import {
  PropType,
  computed,
  onBeforeMount,
  ref,
  watch,
  watchEffect,
} from 'vue';
import { DateTime } from 'luxon';
export interface SdsProduct {
  id: number;
  name: string;
  sds_id: string;
  sds_section2_ghs: {
    id: number;
    sds_id: string;
    sds_product_id: number;
    explosives: string;
    flammableGases: string;
    aerosols: string;
    oxidizingGases: string;
    gasesUnderPressure: string;
    flammableLiquids: string;
    flammableSolids: string;
    selfReactive: string;
    pyrophoricLiquids: string;
    pyrophoricSolids: string;
    selfHeating: string;
    substancesAndMixtures: string;
    oxidizingLiquids: string;
    oxidizingSolids: string;
    organicPeroxides: string;
    corrosiveToMetals: string;
    desensitizedExplosives: string;
    acuteToxicityOral: string;
    acuteToxicityDermal: string;
    acuteToxicityInhalationGases: string;
    acuteToxicityInhalationVapours: string;
    acuteToxicityInhalationDusts: string;
    acuteToxicityInhalationMists: string;
    skinCorrosionIrritation: string;
    seriousEyeDamageIrritation: string;
    respiratorySensitization: string;
    skinSensitization: string;
    germCellMutagenicity: string;
    carcinogenicity: string;
    aspirationHazard: string;
    hazardousToTheAquaticEnvironmentAcute: string;
    hazardousToTheAquaticEnvironmentLongTerm: string;
    hazardousToTheOzoneLayer: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
  sds_section2_label: {
    id: number;
    sds_id: string;
    sds_product_id: number;
    bomb: boolean;
    fire: boolean;
    fire_circle: boolean;
    gas: boolean;
    toxic: boolean;
    corrosion: boolean;
    exclamation: boolean;
    health: boolean;
    environment: boolean;
    signal_words: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
  sds_section2_ghs_reproductive_toxicities: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    text: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section2_ghs_toxicity_single_exposures: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    text: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section2_ghs_toxicity_repeated_exposures: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    text: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section3_list: Array<{
    id: number;
    material_name: string;
    concentration: string;
    encs_number: string;
    ishl_number: string;
    sds_id: string;
    sds_product_id: number;
    sds_section3_cas_list: Array<{
      id: number;
      cas_number: string;
      sds_id: string;
      sds_section3_id: number;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section1_manufacturers: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    name: string;
    address: string;
    phone: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section1_importers: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    name: string;
    address: string;
    phone: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_acgih_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category: string;
    ppm: string;
    amount: string;
    other: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_acgih_id: number;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_acgih_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
  sds_section8_jsoh_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category_concentration: string;
    category_dust: string;
    category_dust_respirable: string;
    ppm: string;
    amount: string;
    other: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_jsoh_id: number;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_jsoh_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
  sds_section8_dnel_dmel_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category_user: string;
    category_term: string;
    category_dust_route: string;
    category_measurement: string;
    ppm: string;
    amount: string;
    other: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_dnel_dmel_id: number;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_dnel_dmel_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
  sds_section15_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    law: string;
    regulation1: string;
    regulation2: string;
    regulation3: string;
    regulation4: string;
    regulation5: string;
    applicable: boolean;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section15_id: number;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section15_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
  sds_section9_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    condition: string;
    flash_point: string;
    physical_condition: string;
    form: string;
    measurement_method: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  productFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
  },
  materialFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
  },
  casFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
  },
  statusList: {
    type: Array as PropType<Array<FormItem>>,
    default: () => [],
  },
  isLoadingSds: {
    type: Boolean,
    defalt: false,
  },
  showSdsDetailView: {
    type: Boolean,
    defalt: false,
  },
  pdf: {
    type: String,
    default: '',
  },
  fileName: {
    type: String,
  },
  publishedAt: {
    type: String as PropType<string | null>,
    required: false,
    default: null,
  },
  revisedAt: {
    type: String as PropType<string | null>,
    required: false,
    default: null,
  },
  createdAt: {
    type: String,
    required: true,
  },
  updatedAt: {
    type: String,
    required: true,
  },
  statusId: {
    type: Number,
    required: true,
  },
  note: {
    type: String,
    required: true,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    default: () => [],
  },
  sdsSection8List: {
    type: Array as PropType<Array<SdsSection8>>,
    required: true,
    default: () => [],
  },
  unNumber: {
    type: String,
    required: true,
  },
  hasPrevSds: {
    type: Boolean,
  },
  hasNextSds: {
    type: Boolean,
  },
  width: {
    type: String,
    default: '70%',
    required: false,
  },
});

const emits = defineEmits<{
  (e: 'update:isValid', bool: boolean): void;
  (e: 'showPrevSds'): void;
  (e: 'showNextSds'): void;
  (e: 'update:showSdsDetailView', bool: boolean): void;
  (e: 'update:productFormItems', data: Array<FormItem>): void;
  (e: 'update:materialFormItems', data: Array<FormItem>): void;
  (e: 'update:casFormItems', data: Array<FormItem>): void;
  (e: 'update:data', d: Object): void;
  (e: 'update:publishedAt', d: Object): void;
  (e: 'update:revisedAt', d: Object): void;
  (e: 'update:statusId', d: Object): void;
  (e: 'update:note', d: Object): void;
  (e: 'update:pdf', d: Object): void;
  (e: 'updateCompanySds'): void;
  (e: 'deleteCompanySds'): void;
  (e: 'update:products', d: Array<SdsProduct>): void;
  (e: 'update:sdsSection8List', data: Array<SdsSection8>): void;
  (e: 'update:unNumber', data: string): void;
  (e: 'cancelEdit'): void;
}>();

const dialog = ref<boolean>(false);
const isEditing = ref<boolean>(false);
const isValidSection1Manufacturers = ref<Array<Array<boolean>>>([]);
const isValidSection1Importers = ref<Array<Array<boolean>>>([]);
const isValidSection2Ghs = ref<Array<boolean>>([]);
const isValidSection2Label = ref<Array<boolean>>([]);
const isValidSection3 = ref<Array<Array<boolean>>>([]);
const isValidSection8 = ref<Array<boolean>>([]);
const isValidSection8ACGIH = ref<Array<Array<boolean>>>([]);
const isValidSection8JSOH = ref<Array<Array<boolean>>>([]);
const isValidSection8DNELDMEL = ref<Array<Array<boolean>>>([]);
const isValidSection9 = ref<Array<Array<boolean>>>([]);
const isValidSection14 = ref<boolean>(false);
const isValidSection15 = ref<Array<Array<boolean>>>([]);
const selectedPdfDisplayDetailViewOption = ref<string>('default');
const productIndex = ref<number>(0);

const isValidForm = computed((): boolean => {
  return (
    isValidSection1Manufacturers.value.flat().every((value) => value == true) &&
    isValidSection1Importers.value.flat().every((value) => value == true) &&
    isValidSection2Ghs.value.flat().every((value) => value == true) &&
    isValidSection2Label.value.flat().every((value) => value == true) &&
    isValidSection3.value.flat().every((value) => value == true) &&
    isValidSection8.value.every((value) => value == true) &&
    isValidSection8ACGIH.value.flat().every((value) => value == true) &&
    isValidSection8JSOH.value.flat().every((value) => value == true) &&
    isValidSection8DNELDMEL.value.flat().every((value) => value == true) &&
    isValidSection9.value.flat().every((value) => value == true) &&
    isValidSection14.value &&
    isValidSection15.value.flat().every((value) => value == true)
  );
});

const getFilteredSection15List = (isApplicable) => {
  return (
    props.products[productIndex.value]?.sds_section15_list?.filter(
      (section15) => section15.applicable === isApplicable
    ) ?? []
  );
};

const closeModal = (): void => {
  dialog.value = false;
};

const startEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';
  isEditing.value = true;
};

// 保存完了時とキャンセル時で挙動を変える。キャンセルをクリックしたら入力前に戻るようにする
const cancelEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';
  isEditing.value = false;
  emits('cancelEdit');
};

const endEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';
  isEditing.value = false;
};

const showPrevSds = () => {
  emits('showPrevSds');
};

const showNextSds = () => {
  emits('showNextSds');
};

const closeSdsDetail = () => {
  emits('update:showSdsDetailView', false);
  isEditing.value = false;
};

const updateProductFormItems = (data: Array<FormItem>): void => {
  emits('update:productFormItems', data);
};

const updateMaterialFormItems = (data: Array<FormItem>): void => {
  emits('update:materialFormItems', data);
};

const updateCasFormItems = (data: Array<FormItem>): void => {
  emits('update:casFormItems', data);
};

const updateProducts = (data: Array<SdsProduct>): void => {
  emits('update:products', data);
};

const addSection1Manufacturer = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_manufacturers.push({
    id: 0,
    sds_id: '',
    sds_product_id: 0,
    name: '-',
    address: '-',
    phone: '-',
    created_at: '',
    updated_at: '',
    deleted_at: '',
  });
  isValidSection1Manufacturers.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection1Importer = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_importers.push({
    id: 0,
    sds_id: '',
    sds_product_id: 0,
    name: '-',
    address: '-',
    phone: '-',
    created_at: '',
    updated_at: '',
    deleted_at: '',
  });
  isValidSection1Importers.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const deleteSection1Manufacturer = (index: number): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_manufacturers.splice(index, 1);
  isValidSection1Manufacturers.value[productIndex.value].splice(index, 1);

  emits('update:products', updatedData);
};

const deleteSection1Importer = (index: number): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_importers.splice(index, 1);
  isValidSection1Importers.value[productIndex.value].splice(index, 1);

  emits('update:products', updatedData);
};

const updateSection1Manufacturers = (
  e: SdsSection1Manufacturer,
  index: number
) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_manufacturers[index] = e;

  emits('update:products', updatedData);
};

const updateSection1Importers = (e: SdsSection1Importer, index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_importers[index] = e;

  emits('update:products', updatedData);
};

const updateSection2Ghs = (e: SdsSection2Ghs) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_ghs = e;

  emits('update:products', updatedData);
};

const updateSection2Label = (e: SdsSection2Label) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label = e;

  emits('update:products', updatedData);
};

const updateSection3 = (e: SdsSection3, index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section3_list[index] = e;

  emits('update:products', updatedData);
};

const deleteSection3 = (index: number): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section3_list.splice(index, 1);
  isValidSection3.value[productIndex.value].splice(index, 1);

  emits('update:data', updatedData);
};

const addSection3 = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section3_list.push({
    id: 0,
    material_name: '-',
    concentration: '-',
    encs_number: '-',
    ishl_number: '-',
    sds_id: '',
    sds_product_id: 0,
    sds_section3_cas_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: '',
  });
  isValidSection3.value[productIndex.value].push(false);

  emits('update:data', updatedData);
};

const addSection8 = (): void => {
  const updatedData = [...props.sdsSection8List];
  updatedData.push({
    id: 0,
    sds_id: '',
    skin_protection: '-',
    created_at: '',
    updated_at: '',
    deleted_at: '',
  });
  isValidSection8.value.push(false);

  emits('update:sdsSection8List', updatedData);
};

const addSection8ACGIH = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_acgih_list.push({
    id: 0,
    sds_id: '',
    sds_product_id: '',
    category: '-',
    ppm: '-',
    amount: '-',
    other: '-',
    material_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: '',
  });
  isValidSection8ACGIH.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection8DNELDMEL = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_dnel_dmel_list.push({
    id: 0,
    sds_id: '',
    sds_product_id: '',
    category_user: '-',
    category_term: '-',
    category_dust_route: '-',
    category_measurement: '-',
    ppm: '-',
    amount: '-',
    other: '-',
    material_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: '',
  });
  isValidSection8DNELDMEL.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection8JSOH = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_jsoh_list.push({
    id: 0,
    sds_id: '',
    sds_product_id: '',
    category_concentration: '-',
    category_dust: '-',
    category_dust_respirable: '-',
    ppm: '-',
    amount: '-',
    other: '-',
    material_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: '',
  });
  isValidSection8JSOH.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const deleteSection8 = (index: number): void => {
  const updatedData = [...props.sdsSection8List];
  updatedData.splice(index, 1);
  isValidSection8.value.splice(index, 1);

  emits('update:sdsSection8List', updatedData);
};

const deleteSection8ACGIH = (index: number): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_acgih_list.splice(index, 1);
  isValidSection8ACGIH.value[productIndex.value].splice(index, 1);

  emits('update:products', updatedData);
};

const deleteSection8DNELDMEL = (index: number): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_dnel_dmel_list.splice(index, 1);
  isValidSection8DNELDMEL.value[productIndex.value].splice(index, 1);

  emits('update:products', updatedData);
};

const deleteSection8JSOH = (index: number): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_jsoh_list.splice(index, 1);
  isValidSection8JSOH.value[productIndex.value].splice(index, 1);

  emits('update:products', updatedData);
};

const findIndexOfApplicable = (data, index, applicable) => {
  let count = 0;
  for (let i = 0; i < data.length; i++) {
    if (data[i].applicable === applicable) {
      if (count === index) {
        return i;
      }
      count++;
    }
  }
  return -1;
};

const addSection15 = (applicable): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section15_list.push({
    id: 0,
    sds_id: '',
    sds_product_id: '',
    law: '',
    regulation1: '',
    regulation2: '',
    regulation3: '',
    regulation4: '',
    regulation5: '',
    applicable: applicable,
    material_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: '',
  });

  isValidSection15.value[productIndex.value] =
    isValidSection15.value[productIndex.value] || [];
  isValidSection15.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const deleteSection15 = (index: number, applicable: boolean): void => {
  const updatedData = [...props.products];
  const data = updatedData[productIndex.value].sds_section15_list;
  const indexOfApplicable = findIndexOfApplicable(data, index, applicable);

  data.splice(indexOfApplicable, 1);
  isValidSection15.value[productIndex.value].splice(index, 1);

  emits('update:products', updatedData);
};

const updateSection15 = (e: SdsSection15, section15Index: number) => {
  const updatedData = [...props.products];
  const data = updatedData[productIndex.value].sds_section15_list;
  const indexOfApplicable = findIndexOfApplicable(
    data,
    section15Index,
    e.applicable
  );

  data.splice(indexOfApplicable, 1, e);
  isValidSection15.value[productIndex.value].splice(section15Index, 1);

  emits('update:products', updatedData);
};

const updateSection8 = (e: SdsSection8, section8Index: number) => {
  const updatedData = [...props.sdsSection8List];
  updatedData[section8Index] = e;

  emits('update:sdsSection8List', updatedData);
};

const updateSection8ACGIH = (e: SdsSection8ACGIH, section8Index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_acgih_list[section8Index] = e;

  emits('update:products', updatedData);
};

const updateSection8DNELDMEL = (
  e: SdsSection8DNELDMEL,
  section8Index: number
) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_dnel_dmel_list[section8Index] =
    e;

  emits('update:products', updatedData);
};

const updateSection8JSOH = (e: SdsSection8JSOH, section8Index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_jsoh_list[section8Index] = e;

  emits('update:products', updatedData);
};

const deleteSection9 = (index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section9_list.splice(index, 1);
  isValidSection9.value[productIndex.value].splice(index, 1);

  emits('update:products', updatedData);
};

const updateSection9 = (e: SdsSection9, index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section9_list[index] = e;

  emits('update:products', updatedData);
};

const addSection9 = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section9_list.push({
    id: 0,
    sds_id: '',
    sds_product_id: 0,
    condition: '-',
    flash_point: '-',
    physical_condition: '-',
    form: '-',
    measurement_method: '-',
    created_at: '',
    updated_at: '',
    deleted_at: '',
  });
  isValidSection9.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const updateCompanySds = () => {
  emits('updateCompanySds');
};

const deleteCompanySds = () => {
  emits('deleteCompanySds');
};

const updatePublishedAt = (e: Object) => {
  emits('update:publishedAt', e);
};

const updateRevisedAt = (e: Object) => {
  emits('update:revisedAt', e);
};

const updateStatusId = (e: Object) => {
  emits('update:statusId', e);
};

const updateNote = (e: Object) => {
  emits('update:note', e);
};

const updatePdf = (e: Object) => {
  emits('update:pdf', e);
};

const updateReproductiveToxicities = (e: Array<ReproductiveToxicity>) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_ghs_reproductive_toxicities = e;

  emits('update:products', updatedData);
};

const updateSpecificTargetOrganToxicitySingleExposures = (
  e: Array<ToxicitySingleExposure>
) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_ghs_toxicity_single_exposures =
    e;

  emits('update:products', updatedData);
};

const updateSpecificTargetOrganToxicityRepeatedExposures = (
  e: Array<ToxicityRepeatedExposure>
) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_ghs_toxicity_repeated_exposures =
    e;

  emits('update:products', updatedData);
};

const updateUnNumber = (e: string) => {
  emits('update:unNumber', e);
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayDetailViewOption.value == 'max'
    ? 'page-width'
    : 'page-fit';
});

watchEffect((): void => {
  const isValid =
    isValidSection1Manufacturers.value.flat().every((value) => value == true) &&
    isValidSection1Importers.value.flat().every((value) => value == true) &&
    isValidSection2Ghs.value.flat().every((value) => value == true) &&
    isValidSection2Label.value.flat().every((value) => value == true) &&
    isValidSection3.value.flat().every((value) => value == true) &&
    isValidSection8.value.every((value) => value == true) &&
    isValidSection8ACGIH.value.flat().every((value) => value == true) &&
    isValidSection8JSOH.value.flat().every((value) => value == true) &&
    isValidSection8DNELDMEL.value.flat().every((value) => value == true) &&
    isValidSection9.value.flat().every((value) => value == true) &&
    isValidSection14.value &&
    isValidSection15.value.flat().every((value) => value == true);
  emits('update:isValid', isValid);
});

const lastUpdatedAt = computed((): string => {
  const updatedAtList: Array<string> = [];
  updatedAtList.push(props.updatedAt);
  for (const product of props.products) {
    updatedAtList.push(product.updated_at);
    updatedAtList.push(product.sds_section2_ghs.updated_at);
    updatedAtList.push(product.sds_section2_label.updated_at);
    updatedAtList.push(...product.sds_section1_importers.map(x => x.updated_at));
    updatedAtList.push(...product.sds_section1_manufacturers.map(x => x.updated_at));
    updatedAtList.push(...product.sds_section2_ghs_reproductive_toxicities.map(x => x.updated_at));
    updatedAtList.push(...product.sds_section2_ghs_toxicity_repeated_exposures.map(x => x.updated_at));
    updatedAtList.push(...product.sds_section2_ghs_toxicity_single_exposures.map(x => x.updated_at));
    updatedAtList.push(...product.sds_section9_list.map(x => x.updated_at));

    for (const section3 of product.sds_section3_list) {
      updatedAtList.push(...section3.sds_section3_cas_list.map(x => x.updated_at));
      updatedAtList.push(section3.updated_at);
    }

    for (const section8 of product.sds_section8_acgih_list) {
      updatedAtList.push(...section8.material_list.map(x => x.updated_at));
      updatedAtList.push(section8.updated_at);
      for (const material of section8.material_list) {
        updatedAtList.push(material.updated_at);  
        updatedAtList.push(...material.cas_list.map(x => x.updated_at));  
      }
    }

    for (const section8 of product.sds_section8_jsoh_list) {
      updatedAtList.push(...section8.material_list.map(x => x.updated_at));
      updatedAtList.push(section8.updated_at);
      for (const material of section8.material_list) {
        updatedAtList.push(material.updated_at);  
        updatedAtList.push(...material.cas_list.map(x => x.updated_at));  
      }
    }

    for (const section8 of product.sds_section8_dnel_dmel_list) {
      updatedAtList.push(...section8.material_list.map(x => x.updated_at));
      updatedAtList.push(section8.updated_at);
      for (const material of section8.material_list) {
        updatedAtList.push(material.updated_at);  
        updatedAtList.push(...material.cas_list.map(x => x.updated_at));  
      }
    }
    
    for (const section15 of product.sds_section15_list) {
      updatedAtList.push(...section15.material_list.map(x => x.updated_at));
      updatedAtList.push(section15.updated_at);
      for (const material of section15.material_list) {
        updatedAtList.push(material.updated_at);  
        updatedAtList.push(...material.cas_list.map(x => x.updated_at));  
      }
    }
  }
  updatedAtList.push(...props.sdsSection8List.map(x => x.updated_at));
  const maxUpdatedAt = DateTime.max(...updatedAtList.map(x => DateTime.fromISO(x)));

  return maxUpdatedAt.setZone('Asia/Tokyo').toFormat('yyyy/MM/dd HH:mm');
});

onBeforeMount(() => {
  isValidSection1Importers.value = props.products.map((product) => {
    return product.sds_section1_importers.map((acgih) => {
      return true;
    });
  });
  isValidSection1Manufacturers.value = props.products.map((product) => {
    return product.sds_section1_manufacturers.map((acgih) => {
      return true;
    });
  });
  isValidSection2Ghs.value = props.products.map((product) => {
    return true;
  });
  isValidSection2Label.value = props.products.map((product) => {
    return true;
  });
  isValidSection3.value = props.products.map((product) => {
    return product.sds_section3_list.map((acgih) => {
      return true;
    });
  });
  isValidSection8ACGIH.value = props.products.map((product) => {
    return product.sds_section8_acgih_list.map((acgih) => {
      return true;
    });
  });
  isValidSection8JSOH.value = props.products.map((product) => {
    return product.sds_section8_jsoh_list.map((acgih) => {
      return true;
    });
  });
  isValidSection8DNELDMEL.value = props.products.map((product) => {
    return product.sds_section8_dnel_dmel_list.map((acgih) => {
      return true;
    });
  });
  isValidSection15.value = props.products.map((product) => {
    return product.sds_section15_list.map((x) => {
      return true;
    });
  });
  isValidSection9.value = props.products.map((product) => {
    return product.sds_section9_list.map((acgih) => {
      return true;
    });
  });
});

watch(
  () => props.products,
  (next, prev) => {
    if (next.length != prev.length) {
      isValidSection1Importers.value = next.map((product) => {
        return product.sds_section1_importers.map((x) => {
          return true;
        });
      });
      isValidSection1Manufacturers.value = next.map((product) => {
        return product.sds_section1_manufacturers.map((x) => {
          return true;
        });
      });
      isValidSection2Ghs.value = props.products.map((product) => {
        return true;
      });
      isValidSection2Label.value = props.products.map((product) => {
        return true;
      });
      isValidSection3.value = next.map((product) => {
        return product.sds_section3_list.map((x) => {
          return true;
        });
      });
      isValidSection8ACGIH.value = next.map((product) => {
        return product.sds_section8_acgih_list.map((x) => {
          return true;
        });
      });
      isValidSection8JSOH.value = next.map((product) => {
        return product.sds_section8_jsoh_list.map((x) => {
          return true;
        });
      });
      isValidSection8DNELDMEL.value = next.map((product) => {
        return product.sds_section8_dnel_dmel_list.map((x) => {
          return true;
        });
      });
      isValidSection9.value = next.map((product) => {
        return product.sds_section9_list.map((x) => {
          return true;
        });
      });
      isValidSection15.value = next.map((product) => {
        return product.sds_section15_list.map((x) => {
          return true;
        });
      });
    }
  },
  { deep: true }
);
</script>
