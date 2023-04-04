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
      <div>最終更新日時: {{ formatToDateTime(updatedAt) }}</div>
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
        <v-btn
          v-if="isAssistantAndMore"
          elevation="0"
          color="primary"
          class="ml-3"
          @click="startEdit"
        >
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
              'col-12': selectedPdfDisplayDetailViewOption === 'none',
              'col-6': selectedPdfDisplayDetailViewOption === 'default',
              'col-8': selectedPdfDisplayDetailViewOption === 'min',
              'col-4': selectedPdfDisplayDetailViewOption === 'max',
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
                :companyName="companyName"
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
                @update:companyName="updateCompanyName"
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
                  1. 化学品及び会社情報(輸入者)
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
              </v-card-text>
              <SdsTableSection2
                :isValid.sync="isValidSection2Ghs"
                :isEditing="isEditing"
                :explosives="explosives"
                :flammableGases="flammableGases"
                :aerosols="aerosols"
                :oxidizingGases="oxidizingGases"
                :gasesUnderPressure="gasesUnderPressure"
                :flammableLiquids="flammableLiquids"
                :flammableSolids="flammableSolids"
                :selfReactive="selfReactive"
                :pyrophoricLiquids="pyrophoricLiquids"
                :pyrophoricSolids="pyrophoricSolids"
                :selfHeating="selfHeating"
                :substancesAndMixtures="substancesAndMixtures"
                :oxidizingLiquids="oxidizingLiquids"
                :oxidizingSolids="oxidizingSolids"
                :organicPeroxides="organicPeroxides"
                :corrosiveToMetals="corrosiveToMetals"
                :desensitizedExplosives="desensitizedExplosives"
                :acuteToxicityOral="acuteToxicityOral"
                :acuteToxicityDermal="acuteToxicityDermal"
                :acuteToxicityInhalationGases="acuteToxicityInhalationGases"
                :acuteToxicityInhalationVapours="acuteToxicityInhalationVapours"
                :acuteToxicityInhalationDusts="acuteToxicityInhalationDusts"
                :acuteToxicityInhalationMists="acuteToxicityInhalationMists"
                :skinCorrosionIrritation="skinCorrosionIrritation"
                :seriousEyeDamageIrritation="seriousEyeDamageIrritation"
                :respiratorySensitization="respiratorySensitization"
                :skinSensitization="skinSensitization"
                :germCellMutagenicity="germCellMutagenicity"
                :carcinogenicity="carcinogenicity"
                :reproductiveToxicities="reproductiveToxicities"
                :specificTargetOrganToxicitySingleExposures="
                  specificTargetOrganToxicitySingleExposures
                "
                :specificTargetOrganToxicityRepeatedExposures="
                  specificTargetOrganToxicityRepeatedExposures
                "
                :aspirationHazard="aspirationHazard"
                :hazardousToTheAquaticEnvironmentAcute="
                  hazardousToTheAquaticEnvironmentAcute
                "
                :hazardousToTheAquaticEnvironmentLongTerm="
                  hazardousToTheAquaticEnvironmentLongTerm
                "
                :hazardousToTheOzoneLayer="hazardousToTheOzoneLayer"
                @update:explosives="updateExplosives"
                @update:flammableGases="updateFlammableGases"
                @update:aerosols="updateAerosols"
                @update:oxidizingGases="updateOxidizingGases"
                @update:gasesUnderPressure="updateGasesUnderPressure"
                @update:flammableLiquids="updateFlammableLiquids"
                @update:flammableSolids="updateFlammableSolids"
                @update:selfReactive="updateSelfReactive"
                @update:pyrophoricLiquids="updatePyrophoricLiquids"
                @update:pyrophoricSolids="updatePyrophoricSolids"
                @update:selfHeating="updateSelfHeating"
                @update:substancesAndMixtures="updateSubstancesAndMixtures"
                @update:oxidizingLiquids="updateOxidizingLiquids"
                @update:oxidizingSolids="updateOxidizingSolids"
                @update:organicPeroxides="updateOrganicPeroxides"
                @update:corrosiveToMetals="updateCorrosiveToMetals"
                @update:desensitizedExplosives="updateDesensitizedExplosives"
                @update:acuteToxicityOral="updateAcuteToxicityOral"
                @update:acuteToxicityDermal="updateAcuteToxicityDermal"
                @update:acuteToxicityInhalationGases="
                  updateAcuteToxicityInhalationGases
                "
                @update:acuteToxicityInhalationVapours="
                  updateAcuteToxicityInhalationVapours
                "
                @update:acuteToxicityInhalationDusts="
                  updateAcuteToxicityInhalationDusts
                "
                @update:acuteToxicityInhalationMists="
                  updateAcuteToxicityInhalationMists
                "
                @update:skinCorrosionIrritation="updateSkinCorrosionIrritation"
                @update:seriousEyeDamageIrritation="
                  updateSeriousEyeDamageIrritation
                "
                @update:respiratorySensitization="
                  updateRespiratorySensitization
                "
                @update:skinSensitization="updateSkinSensitization"
                @update:germCellMutagenicity="updateGermCellMutagenicity"
                @update:carcinogenicity="updateCarcinogenicity"
                @update:reproductiveToxicities="updateReproductiveToxicities"
                @update:specificTargetOrganToxicitySingleExposures="
                  updateSpecificTargetOrganToxicitySingleExposures
                "
                @update:specificTargetOrganToxicityRepeatedExposures="
                  updateSpecificTargetOrganToxicityRepeatedExposures
                "
                @update:aspirationHazard="updateAspirationHazard"
                @update:hazardousToTheAquaticEnvironmentAcute="
                  updateHazardousToTheAquaticEnvironmentAcute
                "
                @update:hazardousToTheAquaticEnvironmentLongTerm="
                  updateHazardousToTheAquaticEnvironmentLongTerm
                "
                @update:hazardousToTheOzoneLayer="
                  updateHazardousToTheOzoneLayer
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
              <SdsTableSection2GHS
                v-if="products.length"
                :isValid.sync="isValidSection2Label"
                :bomb="products[productIndex].sds_section2_label.bomb"
                :fire="products[productIndex].sds_section2_label.fire"
                :fireCircle="
                  products[productIndex].sds_section2_label.fire_circle
                "
                :gas="products[productIndex].sds_section2_label.gas"
                :toxic="products[productIndex].sds_section2_label.toxic"
                :corrosion="products[productIndex].sds_section2_label.corrosion"
                :exclamation="
                  products[productIndex].sds_section2_label.exclamation
                "
                :health="products[productIndex].sds_section2_label.health"
                :environment="
                  products[productIndex].sds_section2_label.environment
                "
                :signalWords="
                  products[productIndex].sds_section2_label.signal_words
                "
                @update:bomb="updateBomb"
                @update:fire="updateFire"
                @update:fireCircle="updateFireCircle"
                @update:gas="updateGas"
                @update:toxic="updateToxic"
                @update:corrosion="updateCorrosion"
                @update:exclamation="updateExclamation"
                @update:health="updateHealth"
                @update:environment="updateEnvironment"
                @update:signalWords="updateSignalWords"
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
                :isValid.sync="isValidSection9[productIndex][index]"
                v-for="(section9, index) in products[productIndex]
                  ?.sds_section9_list ?? []"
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
          </div>
          <div
            v-bind:class="{
              'd-none': selectedPdfDisplayDetailViewOption === 'none',
              'col-6': selectedPdfDisplayDetailViewOption === 'default',
              'col-4': selectedPdfDisplayDetailViewOption === 'min',
              'col-8': selectedPdfDisplayDetailViewOption === 'max',
            }"
          >
            <PdfViewer
              v-if="selectedPdfDisplayDetailViewOption != 'none'"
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
import {
  computed,
  PropType,
  ref,
  watchEffect,
  onBeforeMount,
  watch,
} from 'vue';

import { RoleId } from '@/lib/enum';
import { formatToDateTime } from '@/lib/formatter';
import { pdfDisplayOptions } from '@/lib/formItem';
import { FormItem } from '@/interfaces/lib/model';
import { store } from '@/store/index';
import { readUserProfile } from '@/store/main/getters';

import BaseCardAction from '@/views/components/base/BaseCardAction.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableSection0 from '@/views/components/views/dashboard/SdsTableSection0.vue';
import SdsTableSection14 from '@/views/components/views/dashboard/SdsTableSection14.vue';
import SdsTableSection1Importer, {
  SdsSection1Importer,
} from '@/views/components/views/dashboard/SdsTableSection1Importer.vue';
import SdsTableSection1Manufacturer, {
  SdsSection1Manufacturer,
} from '@/views/components/views/dashboard/SdsTableSection1Manufacturer.vue';
import SdsTableSection2, {
  ReproductiveToxicity,
  ToxicityRepeatedExposure,
  ToxicitySingleExposure,
} from '@/views/components/views/dashboard/SdsTableSection2.vue';
import SdsTableSection2GHS from '@/views/components/views/dashboard/SdsTableSection2GHS.vue';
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

export interface SdsProduct {
  id: number;
  name: string;
  sds_id: string;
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
    sds_product_id: string;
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
      sds_section8_acgih_id: string;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_acgih_material_id: string;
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
    sds_product_id: string;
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
      sds_section8_jsoh_id: string;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_jsoh_material_id: string;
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
    sds_product_id: string;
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
      sds_section8_dnel_dmel_id: string;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_dnel_dmel_material_id: string;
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
  companyName: {
    type: String,
    required: true,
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
  explosives: {
    type: String,
    required: true,
    default: '',
  },
  flammableGases: {
    type: String,
    required: true,
    default: '',
  },
  aerosols: {
    type: String,
    required: true,
    default: '',
  },
  oxidizingGases: {
    type: String,
    required: true,
    default: '',
  },
  gasesUnderPressure: {
    type: String,
    required: true,
    default: '',
  },
  flammableLiquids: {
    type: String,
    required: true,
    default: '',
  },
  flammableSolids: {
    type: String,
    required: true,
    default: '',
  },
  selfReactive: {
    type: String,
    required: true,
    default: '',
  },
  pyrophoricLiquids: {
    type: String,
    required: true,
    default: '',
  },
  pyrophoricSolids: {
    type: String,
    required: true,
    default: '',
  },
  selfHeating: {
    type: String,
    required: true,
    default: '',
  },
  substancesAndMixtures: {
    type: String,
    required: true,
    default: '',
  },
  oxidizingLiquids: {
    type: String,
    required: true,
    default: '',
  },
  oxidizingSolids: {
    type: String,
    required: true,
    default: '',
  },
  organicPeroxides: {
    type: String,
    required: true,
    default: '',
  },
  corrosiveToMetals: {
    type: String,
    required: true,
    default: '',
  },
  desensitizedExplosives: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityOral: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityDermal: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityInhalationGases: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityInhalationVapours: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityInhalationDusts: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityInhalationMists: {
    type: String,
    required: true,
    default: '',
  },
  skinCorrosionIrritation: {
    type: String,
    required: true,
    default: '',
  },
  seriousEyeDamageIrritation: {
    type: String,
    required: true,
    default: '',
  },
  respiratorySensitization: {
    type: String,
    required: true,
    default: '',
  },
  skinSensitization: {
    type: String,
    required: true,
    default: '',
  },
  germCellMutagenicity: {
    type: String,
    required: true,
    default: '',
  },
  carcinogenicity: {
    type: String,
    required: true,
    default: '',
  },
  reproductiveToxicities: {
    type: Array as PropType<Array<ReproductiveToxicity>>,
    required: true,
    default: () => [],
  },
  specificTargetOrganToxicitySingleExposures: {
    type: Array as PropType<Array<ToxicitySingleExposure>>,
    required: true,
    default: () => [],
  },
  specificTargetOrganToxicityRepeatedExposures: {
    type: Array as PropType<Array<ToxicityRepeatedExposure>>,
    required: true,
    default: () => [],
  },
  sdsSection8List: {
    type: Array as PropType<Array<SdsSection8>>,
    required: true,
    default: () => [],
  },
  aspirationHazard: {
    type: String,
    required: true,
    default: '',
  },
  hazardousToTheAquaticEnvironmentAcute: {
    type: String,
    required: true,
    default: '',
  },
  hazardousToTheAquaticEnvironmentLongTerm: {
    type: String,
    required: true,
    default: '',
  },
  hazardousToTheOzoneLayer: {
    type: String,
    required: true,
    default: '',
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
  (e: 'update:companyName', d: Object): void;
  (e: 'update:statusId', d: Object): void;
  (e: 'update:note', d: Object): void;
  (e: 'update:pdf', d: Object): void;
  (e: 'updateCompanySds'): void;
  (e: 'deleteCompanySds'): void;
  (e: 'update:products', d: Array<SdsProduct>): void;
  (e: 'update:explosives', data: string): void;
  (e: 'update:flammableGases', data: string): void;
  (e: 'update:aerosols', data: string): void;
  (e: 'update:oxidizingGases', data: string): void;
  (e: 'update:gasesUnderPressure', data: string): void;
  (e: 'update:flammableLiquids', data: string): void;
  (e: 'update:flammableSolids', data: string): void;
  (e: 'update:selfReactive', data: string): void;
  (e: 'update:pyrophoricLiquids', data: string): void;
  (e: 'update:pyrophoricSolids', data: string): void;
  (e: 'update:selfHeating', data: string): void;
  (e: 'update:substancesAndMixtures', data: string): void;
  (e: 'update:oxidizingLiquids', data: string): void;
  (e: 'update:oxidizingSolids', data: string): void;
  (e: 'update:organicPeroxides', data: string): void;
  (e: 'update:corrosiveToMetals', data: string): void;
  (e: 'update:desensitizedExplosives', data: string): void;
  (e: 'update:acuteToxicityOral', data: string): void;
  (e: 'update:acuteToxicityDermal', data: string): void;
  (e: 'update:acuteToxicityInhalationGases', data: string): void;
  (e: 'update:acuteToxicityInhalationVapours', data: string): void;
  (e: 'update:acuteToxicityInhalationDusts', data: string): void;
  (e: 'update:acuteToxicityInhalationMists', data: string): void;
  (e: 'update:skinCorrosionIrritation', data: string): void;
  (e: 'update:seriousEyeDamageIrritation', data: string): void;
  (e: 'update:respiratorySensitization', data: string): void;
  (e: 'update:skinSensitization', data: string): void;
  (e: 'update:germCellMutagenicity', data: string): void;
  (e: 'update:carcinogenicity', data: string): void;
  (e: 'update:reproductiveToxicities', data: Array<ReproductiveToxicity>): void;
  (
    e: 'update:specificTargetOrganToxicitySingleExposures',
    data: Array<ToxicitySingleExposure>
  ): void;
  (
    e: 'update:specificTargetOrganToxicityRepeatedExposures',
    data: Array<ToxicityRepeatedExposure>
  ): void;
  (e: 'update:sdsSection8List', data: Array<SdsSection8>): void;
  (e: 'update:aspirationHazard', data: string): void;
  (e: 'update:hazardousToTheAquaticEnvironmentAcute', data: string): void;
  (e: 'update:hazardousToTheAquaticEnvironmentLongTerm', data: string): void;
  (e: 'update:hazardousToTheOzoneLayer', data: string): void;
  (e: 'update:unNumber', data: string): void;
  (e: 'cancelEdit'): void;
}>();

const isAssistantAndMore = computed((): boolean => {
  const roleId = readUserProfile(store)['role_id'];

  return roleId >= RoleId.ASSISTANT.value;
});

const dialog = ref<boolean>(false);
const isEditing = ref<boolean>(false);
const isValidSection1Manufacturers = ref<Array<Array<boolean>>>([]);
const isValidSection1Importers = ref<Array<Array<boolean>>>([]);
const isValidSection2Ghs = ref<boolean>(false);
const isValidSection2Label = ref<boolean>(false);
const isValidSection3 = ref<Array<Array<boolean>>>([]);
const isValidSection8 = ref<Array<boolean>>([]);
const isValidSection8ACGIH = ref<Array<Array<boolean>>>([]);
const isValidSection8JSOH = ref<Array<Array<boolean>>>([]);
const isValidSection8DNELDMEL = ref<Array<Array<boolean>>>([]);
const isValidSection9 = ref<Array<Array<boolean>>>([]);
const isValidSection14 = ref<boolean>(false);
const selectedPdfDisplayDetailViewOption = ref<string>('none');
const productIndex = ref<number>(0);

const isValidForm = computed((): boolean => {
  return (
    isValidSection1Manufacturers.value.flat().every((value) => value == true) &&
    isValidSection1Importers.value.flat().every((value) => value == true) &&
    isValidSection2Ghs.value &&
    isValidSection2Label.value &&
    isValidSection3.value.flat().every((value) => value == true) &&
    isValidSection8.value.every((value) => value == true) &&
    isValidSection8ACGIH.value.flat().every((value) => value == true) &&
    isValidSection8JSOH.value.flat().every((value) => value == true) &&
    isValidSection8DNELDMEL.value.flat().every((value) => value == true) &&
    isValidSection9.value.flat().every((value) => value == true) &&
    isValidSection14.value
  );
});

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

const updateCompanyName = (e: Object) => {
  emits('update:companyName', e);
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

const updateBomb = (e: boolean) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.bomb = e;

  emits('update:products', updatedData);
};

const updateFire = (e: boolean) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.fire = e;

  emits('update:products', updatedData);
};

const updateFireCircle = (e: boolean) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.fire_circle = e;

  emits('update:products', updatedData);
};

const updateGas = (e: boolean) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.gas = e;

  emits('update:products', updatedData);
};

const updateToxic = (e: boolean) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.toxic = e;

  emits('update:products', updatedData);
};

const updateCorrosion = (e: boolean) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.corrosion = e;

  emits('update:products', updatedData);
};

const updateExclamation = (e: boolean) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.exclamation = e;

  emits('update:products', updatedData);
};

const updateHealth = (e: boolean) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.health = e;

  emits('update:products', updatedData);
};

const updateEnvironment = (e: boolean) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.environment = e;

  emits('update:products', updatedData);
};

const updateSignalWords = (e: string) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label.signal_words = e;

  emits('update:products', updatedData);
};

const updateExplosives = (e: string) => {
  emits('update:explosives', e);
};

const updateFlammableGases = (e: string) => {
  emits('update:flammableGases', e);
};
const updateAerosols = (e: string) => {
  emits('update:aerosols', e);
};
const updateOxidizingGases = (e: string) => {
  emits('update:oxidizingGases', e);
};
const updateGasesUnderPressure = (e: string) => {
  emits('update:gasesUnderPressure', e);
};
const updateFlammableLiquids = (e: string) => {
  emits('update:flammableLiquids', e);
};
const updateFlammableSolids = (e: string) => {
  emits('update:flammableSolids', e);
};
const updateSelfReactive = (e: string) => {
  emits('update:selfReactive', e);
};
const updatePyrophoricLiquids = (e: string) => {
  emits('update:pyrophoricLiquids', e);
};
const updatePyrophoricSolids = (e: string) => {
  emits('update:pyrophoricSolids', e);
};
const updateSelfHeating = (e: string) => {
  emits('update:selfHeating', e);
};
const updateSubstancesAndMixtures = (e: string) => {
  emits('update:substancesAndMixtures', e);
};
const updateOxidizingLiquids = (e: string) => {
  emits('update:oxidizingLiquids', e);
};
const updateOxidizingSolids = (e: string) => {
  emits('update:oxidizingSolids', e);
};
const updateOrganicPeroxides = (e: string) => {
  emits('update:organicPeroxides', e);
};
const updateCorrosiveToMetals = (e: string) => {
  emits('update:corrosiveToMetals', e);
};
const updateDesensitizedExplosives = (e: string) => {
  emits('update:desensitizedExplosives', e);
};
const updateAcuteToxicityOral = (e: string) => {
  emits('update:acuteToxicityOral', e);
};
const updateAcuteToxicityDermal = (e: string) => {
  emits('update:acuteToxicityDermal', e);
};
const updateAcuteToxicityInhalationGases = (e: string) => {
  emits('update:acuteToxicityInhalationGases', e);
};
const updateAcuteToxicityInhalationVapours = (e: string) => {
  emits('update:acuteToxicityInhalationVapours', e);
};
const updateAcuteToxicityInhalationDusts = (e: string) => {
  emits('update:acuteToxicityInhalationDusts', e);
};
const updateAcuteToxicityInhalationMists = (e: string) => {
  emits('update:acuteToxicityInhalationMists', e);
};
const updateSkinCorrosionIrritation = (e: string) => {
  emits('update:skinCorrosionIrritation', e);
};
const updateSeriousEyeDamageIrritation = (e: string) => {
  emits('update:seriousEyeDamageIrritation', e);
};
const updateRespiratorySensitization = (e: string) => {
  emits('update:respiratorySensitization', e);
};
const updateSkinSensitization = (e: string) => {
  emits('update:skinSensitization', e);
};
const updateGermCellMutagenicity = (e: string) => {
  emits('update:germCellMutagenicity', e);
};
const updateCarcinogenicity = (e: string) => {
  emits('update:carcinogenicity', e);
};
const updateAspirationHazard = (e: string) => {
  emits('update:aspirationHazard', e);
};
const updateHazardousToTheAquaticEnvironmentAcute = (e: string) => {
  emits('update:hazardousToTheAquaticEnvironmentAcute', e);
};
const updateHazardousToTheAquaticEnvironmentLongTerm = (e: string) => {
  emits('update:hazardousToTheAquaticEnvironmentLongTerm', e);
};
const updateHazardousToTheOzoneLayer = (e: string) => {
  emits('update:hazardousToTheOzoneLayer', e);
};

const updateReproductiveToxicities = (e: Array<ReproductiveToxicity>) => {
  emits('update:reproductiveToxicities', e);
};

const updateSpecificTargetOrganToxicitySingleExposures = (
  e: Array<ToxicitySingleExposure>
) => {
  emits('update:specificTargetOrganToxicitySingleExposures', e);
};

const updateSpecificTargetOrganToxicityRepeatedExposures = (
  e: Array<ToxicityRepeatedExposure>
) => {
  emits('update:specificTargetOrganToxicityRepeatedExposures', e);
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
    isValidSection2Ghs.value &&
    isValidSection2Label.value &&
    isValidSection3.value.flat().every((value) => value == true) &&
    isValidSection8.value.every((value) => value == true) &&
    isValidSection8ACGIH.value.flat().every((value) => value == true) &&
    isValidSection8JSOH.value.flat().every((value) => value == true) &&
    isValidSection8DNELDMEL.value.flat().every((value) => value == true) &&
    isValidSection9.value.flat().every((value) => value == true) &&
    isValidSection14.value;
  emits('update:isValid', isValid);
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
    }
  },
  { deep: true }
);
</script>
