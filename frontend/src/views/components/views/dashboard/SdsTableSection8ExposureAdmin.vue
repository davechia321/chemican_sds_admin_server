<template>
  <div>
    <template>
      <v-expansion-panels readonly multiple flat v-model="expanded">
        <v-expansion-panel>
          <v-expansion-panel-header
            ><span class="font-weight-bold"
              >ACGIH・ACGIH OEL</span
            ></v-expansion-panel-header
          >
          <v-divider></v-divider>
          <v-expansion-panel-content class="pt-3 primary-bg">
            <div class="detail-table">
              <v-simple-table>
                <template v-slot:default>
                  <thead>
                    <tr>
                      <th style="width: 15%;">成分名</th>
                      <th style="width: 15%;">CAS</th>
                      <th style="width: 15%;">区分</th>
                      <th style="width: 15%;">ppm</th>
                      <th style="width: 15%;">mg/m3</th>
                      <th style="width: 15%;">その他</th>
                      <th style="width: 10%;" v-if="isEditing"></th>
                    </tr>
                  </thead>
                  <tbody
                    v-for="(acgih, index) in acgihs"
                    :key="index"
                  >
                    <tr
                      :style="{
                        textDecoration: !!acgih.deleted_at
                          ? 'line-through'
                          : 'none',
                      }"
                    >
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-acgih-material-name"
                      >
                        {{
                          acgih.material_list
                            .map((item) => item.material_name)
                            .join(', ')
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-acgih-cas-number"
                      >
                        {{
                          acgih.material_list
                            .map((item) =>
                              item.cas_list
                                .map((cas) => cas.cas_number)
                                .join(', ')
                            )
                            .join(', ')
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-acgih-category"
                      >
                        {{ acgih.category }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-acgih-concentration"
                      >
                        {{
                          acgih.concentration
                            ? acgih.concentration + acgih.concentration_unit
                            : ''
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-acgih-amount"
                      >
                        {{ acgih.amount ? acgih.amount + acgih.amount_unit : '' }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-acgih-other"
                      >{{ acgih.other }}</td>
                      <td v-if="isEditing">
                        <v-btn
                          @click="
                            openEditAcgihModal();
                            section8AcgihIndex = index;
                            parseSection8Acgih(acgih);
                          "
                          :disabled="!isEditing || !!acgih.deleted_at"
                          x-small
                          fab
                          depressed
                          color="primary"
                          class="mr-2"
                        >
                          <v-icon>mdi-pencil</v-icon>
                        </v-btn>
                        <v-btn
                          v-if="!acgih.deleted_at"
                          @click="
                            openDeleteAcgihModal();
                            section8AcgihIndex = index;
                          "
                          :disabled="!isEditing || !!acgih.deleted_at"
                          x-small
                          fab
                          depressed
                          color="error"
                        >
                          <v-icon>mdi-minus</v-icon>
                        </v-btn>
                        <v-btn
                          v-else
                          :disabled="!isEditing || !acgih.deleted_at"
                          @click="
                            section8AcgihIndex = index;
                            openRescueAcgihModal();
                          "
                          x-small
                          fab
                          depressed
                          color="primary"
                        >
                          <v-icon>mdi-delete-clock-outline</v-icon>
                        </v-btn>
                      </td>
                    </tr>
                  </tbody>
                </template>
              </v-simple-table>
            </div>
          </v-expansion-panel-content>
        </v-expansion-panel>
      </v-expansion-panels>
    </template>
    <template>
      <v-expansion-panels readonly multiple flat v-model="expanded">
        <v-expansion-panel>
          <v-expansion-panel-header
            ><span class="font-weight-bold"
              >日本産業衛生学会（産衛学会） ; Japanese Society of Occupational Health（JSOH）、OEL</span
            ></v-expansion-panel-header
          >
          <v-divider></v-divider>
          <v-expansion-panel-content class="pt-3 primary-bg">
            <div class="detail-table">
              <v-simple-table>
                <template v-slot:default>
                  <thead>
                    <tr>
                      <th style="width: 13%;">成分名</th>
                      <th style="width: 13%;">CAS</th>
                      <th style="width: 13%;">粉塵の区分</th>
                      <th style="width: 13%;">吸引性区分</th>
                      <th style="width: 13%;">ppm</th>
                      <th style="width: 13%;">mg/m3</th>
                      <th style="width: 13%;">その他</th>
                      <th style="width: 9%;" v-if="isEditing"></th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr
                      v-for="(jsoh, index) in jsohs"
                      :key="index"
                      :style="{
                        textDecoration: !!jsoh.deleted_at ? 'line-through' : 'none',
                      }"
                    >
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-jsoh-material-name"
                      >
                        {{
                          jsoh.material_list
                            .map((item) => item.material_name)
                            .join(', ')
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-jsoh-cas-number"
                      >
                        {{
                          jsoh.material_list
                            .map((item) =>
                              item.cas_list
                                .map((cas) => cas.cas_number)
                                .join(', ')
                            )
                            .join(', ')
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-jsoh-category-dust"
                      >
                        {{ jsoh.category_dust }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-jsoh-category-dust-respirable"
                      >
                        {{ jsoh.category_dust_respirable }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-jsoh-concentration"
                      >
                        {{
                          jsoh.concentration
                            ? jsoh.concentration + jsoh.concentration_unit
                            : ''
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-jsoh-amount"
                      >
                        {{ jsoh.amount ? jsoh.amount + jsoh.amount_unit : '' }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-jsoh-other"
                      >
                        {{ jsoh.other }}
                      </td>
                      <td v-if="isEditing">
                        <v-btn
                          @click="
                            openEditJsohModal();
                            section8JsohIndex = index;
                            parseSection8Jsoh(jsoh);
                          "
                          :disabled="!isEditing || !!jsoh.deleted_at"
                          x-small
                          fab
                          depressed
                          color="primary"
                          class="mr-2"
                        >
                          <v-icon>mdi-pencil</v-icon>
                        </v-btn>
                        <v-btn
                          v-if="!jsoh.deleted_at"
                          @click="
                            openDeleteJsohModal();
                            section8JsohIndex = index;
                          "
                          :disabled="!isEditing || !!jsoh.deleted_at"
                          x-small
                          fab
                          depressed
                          color="error"
                        >
                          <v-icon>mdi-minus</v-icon>
                        </v-btn>
                        <v-btn
                          v-else
                          :disabled="!isEditing || !jsoh.deleted_at"
                          @click="
                            section8JsohIndex = index;
                            openRescueJsohModal();
                          "
                          x-small
                          fab
                          depressed
                          color="primary"
                        >
                          <v-icon>mdi-delete-clock-outline</v-icon>
                        </v-btn>                      
                      </td>
                    </tr>
                  </tbody>
                </template>
              </v-simple-table>
            </div>
          </v-expansion-panel-content>
        </v-expansion-panel>
      </v-expansion-panels>
    </template>
    <template>
      <v-expansion-panels readonly multiple flat v-model="expanded">
        <v-expansion-panel>
          <v-expansion-panel-header
            ><span class="font-weight-bold"
              >DNEL・DMEL</span
            ></v-expansion-panel-header
          >
          <v-divider></v-divider>
          <v-expansion-panel-content class="pt-3 primary-bg">
            <div class="detail-table">
              <v-simple-table>
                <template v-slot:default>
                    <thead>
                    <tr>
                      <th style="width: 10%;">成分名</th>
                      <th style="width: 10%;">CAS</th>
                      <th style="width: 10%;">対象者</th>
                      <th style="width: 10%;">期間</th>
                      <th style="width: 10%;">経路</th>
                      <th style="width: 10%;">計測区分</th>
                      <th style="width: 10%;">ppm</th>
                      <th style="width: 10%;">mg/m3</th>
                      <th style="width: 10%;">その他</th>
                      <th style="width: 10%;" v-if="isEditing"></th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr
                      v-for="(dnelDmel, index) in dnelDmels"
                      :key="index"
                      :style="{
                        textDecoration: dnelDmel.deleted_at
                          ? 'line-through'
                          : 'none',
                      }"
                    >
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-dnel-dmel-material-name"
                      >
                        {{
                          dnelDmel.material_list
                            .map((item) => item.material_name)
                            .join(', ')
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-dnel-dmel-cas-number"
                      >
                        {{
                          dnelDmel.material_list
                            .map((item) =>
                              item.cas_list
                                .map((cas) => cas.cas_number)
                                .join(', ')
                            )
                            .join(', ')
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-dnel-dmel-category-user"
                      >
                        {{ dnelDmel.category_user }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-dnel-dmel-category-term"
                      >
                        {{ dnelDmel.category_term }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-dnel-dmel-category-dust-route"
                      >
                        {{ dnelDmel.category_dust_route }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-dnel-dmel-category-measurement"
                      >
                        {{ dnelDmel.category_measurement }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-dnel-dmel-concentration"
                      >
                        {{
                          dnelDmel.concentration
                            ? dnelDmel.concentration + dnelDmel.concentration_unit
                            : ''
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-dnel-dmel-amount"
                      >
                        {{
                          dnelDmel.amount
                            ? dnelDmel.amount + dnelDmel.amount_unit
                            : ''
                        }}
                      </td>
                      <td
                        data-cy="sds_table_section8_admin_section8__data-table__section8-dnel-dmel-other"
                      >
                        {{ dnelDmel.other }}
                      </td>
                      <td v-if="isEditing">
                        <v-btn
                          @click="
                            openEditDnelDmelModal();
                            section8DnelDmelIndex = index;
                            parseSection8DnelDmel(dnelDmel);
                          "
                          :disabled="!isEditing || !!dnelDmel.deleted_at"
                          x-small
                          fab
                          depressed
                          color="primary"
                          class="mr-2"
                        >
                          <v-icon>mdi-pencil</v-icon>
                        </v-btn>
                        <v-btn
                          v-if="!dnelDmel.deleted_at"
                          @click="
                            openDeleteDnelDmelModal();
                            section8DnelDmelIndex = index;
                          "
                          :disabled="!isEditing || !!dnelDmel.deleted_at"
                          x-small
                          fab
                          depressed
                          color="error"
                        >
                          <v-icon>mdi-minus</v-icon>
                        </v-btn>
                        <v-btn
                          v-else
                          :disabled="!isEditing || !dnelDmel.deleted_at"
                          @click="
                            section8DnelDmelIndex = index;
                            openRescueDnelDmelModal();
                          "
                          x-small
                          fab
                          depressed
                          color="primary"
                        >
                          <v-icon>mdi-delete-clock-outline</v-icon>
                        </v-btn>
                      </td>
                    </tr>
                  </tbody>
                </template>
              </v-simple-table>
            </div>
          </v-expansion-panel-content>
        </v-expansion-panel>
      </v-expansion-panels>
    </template>
    <v-dialog v-if="isEditing" v-model="modalDeleteAcgih" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          本当に削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteAcgihData();
              closeDeleteAcgihModal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteAcgihModal">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalDeleteDnelDmel" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          本当に削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteDnelDmelData();
              closeDeleteDnelDmelModal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteDnelDmelModal">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalDeleteJsoh" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          本当に削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteJsohData();
              closeDeleteJsohModal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteJsohModal">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="modalRescueAcgih"
      v-model="modalRescueAcgih"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第8章のデータの削除フラグを外しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueAcgihModal()">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueAcgihData();
              closeRescueAcgihModal();
            "
          >
            削除フラグを外す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="modalRescueJsoh"
      v-model="modalRescueJsoh"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第8章のデータの削除フラグを外しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueJsohModal()">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueJsohData();
              closeRescueJsohModal();
            "
          >
            削除フラグを外す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="modalRescueDnelDmel"
      v-model="modalRescueDnelDmel"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第8章のデータの削除フラグを外しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueDnelDmelModal()">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueDnelDmelData();
              closeRescueDnelDmelModal();
            "
          >
            削除フラグを外す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditAcgih" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          編集を行なってください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <v-form class="flex-table-container">
            <v-container class="px-5 mt-5">
              <v-row>
                <v-col cols="12">
                  <template>
                    <v-combobox
                      :readonly="!isEditing"
                      :value="materialName"
                      :items="materialFormItems"
                      @change="updateMaterialName"
                      label="化学物質名 / Chemical Name"
                      outlined
                      class="sds-input"
                    />
                    <v-combobox
                      v-model="cas"
                      :readonly="!isEditing"
                      :items="casFormItems"
                      :disabled="!materialName"
                      label="CAS番号 / CAS Number・CAS RN"
                      outlined
                      multiple
                      chips
                      small-chips
                      deletable-chips
                      class="sds-input"
                    />
                    <template>
                      <v-select
                        :readonly="!isEditing"
                        v-model="updatedSection8ACGIH.category"
                        :items="section8ACGIHCateoryList"
                        :rules="[required]"
                        label="区分 / Category"
                        outlined
                        class="sds-input"
                      ></v-select>
                    </template>
                    <div class="d-flex">
                      <v-text-field
                        v-model="updatedSection8ACGIH.concentration"
                        :rules="[isFloatOrNull]"
                        @input="updateConcentration"
                        label="許容濃度(ppm)"
                        outlined
                        clearable
                        type="number"
                        class="mr-1 flex-grow-1"
                        suffix="ppm"
                      ></v-text-field>
                      <v-text-field
                        v-model="updatedSection8ACGIH.amount"
                        :rules="[isFloatOrNull]"
                        label="許容濃度(mg/m3)"
                        outlined
                        clearable
                        type="number"
                        class="ml-1 flex-grow-1"
                        suffix="mg/m3"
                      ></v-text-field>
                    </div>
                    <v-text-field
                      :readonly="!isEditing"
                      v-model="updatedSection8ACGIH.other"
                      label="その他"
                      outlined
                      class="sds-input"
                    ></v-text-field>
                  </template>
                </v-col>
                <v-col aria-controls="2" class="add-button-position">
                  <v-btn
                    @click="
                      closeEditAcgihModal();
                      editAcgih();
                      clearForm();
                    "
                    color="primary"
                    height="56"
                  >
                    変更する
                  </v-btn>
                </v-col>
              </v-row>
            </v-container>
          </v-form>
        </template>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="
              closeEditAcgihModal();
              clearForm();
            "
          >
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditJsoh" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          編集を行なってください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <v-form class="flex-table-container">
            <v-container class="px-5 mt-5">
              <v-row>
                <v-col cols="12">
                  <template>
                    <v-combobox
                      :readonly="!isEditing"
                      :value="materialName"
                      :items="materialFormItems"
                      @change="updateMaterialName"
                      label="化学物質名 / Chemical Name"
                      outlined
                      class="sds-input"
                    />
                    <v-combobox
                      :readonly="!isEditing"
                      v-model="cas"
                      label="CAS番号 / CAS Number・CAS RN"
                      :items="casFormItems"
                      :disabled="!materialName"
                      outlined
                      multiple
                      chips
                      small-chips
                      deletable-chips
                      class="sds-input"
                    />
                    <template>
                      <v-select
                        :readonly="!isEditing"
                        v-model="updatedSection8JSOH.category_dust"
                        :items="section8JSOHCategoryDustList"
                        label="粉塵の区分 / JSOH Dust Class"
                        outlined
                        class="sds-input"
                      ></v-select>
                      <v-select
                        :readonly="!isEditing"
                        v-model="updatedSection8JSOH.category_dust_respirable"
                        :items="section8JSOHCategoryDustRespirableList"
                        label="吸引性区分"
                        outlined
                        class="sds-input"
                      ></v-select>
                    </template>
                    <div class="d-flex mt-5">
                      <v-text-field
                        v-model.number="updatedSection8JSOH.concentration"
                        :rules="[isFloatOrNull]"
                        label="ppm"
                        clearable
                        outlined
                        type="number"
                        class="mr-2 flex-grow-1"
                      ></v-text-field>
                      <span class="align-self-center mr-4">ppm</span>
                      <v-text-field
                        v-model.number="updatedSection8JSOH.amount"
                        :rules="[isFloatOrNull]"
                        label="mg/m3"
                        clearable
                        outlined
                        type="number"
                        class="mr-2 flex-grow-1"
                      ></v-text-field>
                      <span class="align-self-center">mg/m3</span>
                    </div>
                    <v-text-field
                      :readonly="!isEditing"
                      v-model="updatedSection8JSOH.other"
                      label="その他"
                      outlined
                      class="sds-input"
                    ></v-text-field>
                  </template>
                </v-col>
                <v-col aria-controls="2" class="add-button-position">
                  <v-btn
                    color="primary"
                    height="56"
                    @click="
                      closeEditJsohModal();
                      editJsoh();
                      clearForm();
                    "
                  >
                    変更する
                  </v-btn>
                </v-col>
              </v-row>
            </v-container>
          </v-form>
        </template>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="
              closeEditJsohModal();
              clearForm();
            "
          >
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditDnelDmel" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          編集を行なってください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <v-form class="flex-table-container">
            <v-container class="px-5 mt-5">
              <v-row>
                <v-col cols="12">
                  <template>
                    <v-combobox
                      :readonly="!isEditing"
                      :value="materialName"
                      :items="materialFormItems"
                      @change="updateMaterialName"
                      label="化学物質名 / Chemical Name"
                      outlined
                      class="sds-input"
                    />
                    <v-combobox
                      v-model="cas"
                      :readonly="!isEditing"
                      :items="casFormItems"
                      :disabled="!materialName"
                      label="CAS番号 / CAS Number・CAS RN"
                      outlined
                      multiple
                      chips
                      small-chips
                      deletable-chips
                      class="sds-input"
                    />
                    <template>
                      <v-select
                        :readonly="!isEditing"
                        v-model="updatedSection8DNELDMEL.category_user"
                        :items="section8DNELDMELCateoryUserList"
                        label="対象者 / DNEL/DMEL Concerned"
                        outlined
                        class="sds-input"
                      ></v-select>
                      <v-select
                        :readonly="!isEditing"
                        v-model="updatedSection8DNELDMEL.category_term"
                        :items="section8DNELDMELCateoryTermList"
                        label="期間 / DNEL/DMEL Term"
                        outlined
                        class="sds-input"
                      ></v-select>
                      <v-select
                        :readonly="!isEditing"
                        v-model="updatedSection8DNELDMEL.category_dust_route"
                        :items="section8DNELDMELCateoryDustRouteList"
                        label="経路 / DNEL/DMEL Path"
                        outlined
                        class="sds-input"
                      ></v-select>
                      <v-select
                        :items="section8DNELDMELCateoryMeasurementList"
                        v-model="updatedSection8DNELDMEL.category_measurement"
                        :readonly="!isEditing"
                        name="categoryMeasurement"
                        label="計測区分 / DNEL/DMEL Measurement"
                        type="text"
                        hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                        chips
                        outlined
                      />
                    </template>
                    <div class="d-flex mt-5">
                      <v-text-field
                        v-model="updatedSection8DNELDMEL.concentration"
                        :rules="[isFloatOrNull]"
                        label="ppm"
                        outlined
                        clearable
                        type="number"
                        class="mr-2 flex-grow-1"
                      ></v-text-field>
                      <span class="align-self-center mr-4">ppm</span>
                      <v-text-field
                        v-model.number="updatedSection8DNELDMEL.amount"
                        :rules="[isFloatOrNull]"
                        label="mg/m3"
                        clearable
                        outlined
                        type="number"
                        class="mr-2 flex-grow-1"
                      ></v-text-field>
                      <span class="align-self-center">mg/m3</span>
                    </div>
                    <v-text-field
                      :readonly="!isEditing"
                      v-model="updatedSection8DNELDMEL.other"
                      label="その他"
                      outlined
                      class="sds-input"
                    ></v-text-field>
                  </template>
                </v-col>
                <v-col aria-controls="2" class="add-button-position">
                  <v-btn
                    color="primary"
                    height="56"
                    @click="
                      editDnelDmel();
                      closeEditDnelDmelModal();
                      clearForm();
                    "
                  >
                    変更する
                  </v-btn>
                </v-col>
              </v-row>
            </v-container>
          </v-form>
        </template>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="
              closeEditDnelDmelModal();
              clearForm();
            "
          >
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import {
  computed,
  onMounted,
  PropType,
  ref,
  onUpdated,
  reactive,
  watch,
} from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import {
  SdsSection8ACGIH,
  SdsSection8JSOH,
  SdsSection8DNELDMEL,
} from '@/interfaces/model/admin/sds';
import {
  NewSdsSection8ACGIH,
  NewSdsSection8JSOH,
  NewSdsSection8DNELDMEL,
} from '@/lib/constructor/model/admin/sds'

import {
  textFormList,
  section8ACGIHCateoryList,
  section8DNELDMELCateoryUserList,
  section8DNELDMELCateoryTermList,
  section8TypeList,
  section8DNELDMELCateoryDustRouteList,
  section8DNELDMELCateoryMeasurementList,
  section8JSOHCategoryConcentrationList,
  section8JSOHCategoryDustList,
  section8JSOHCategoryDustRespirableList,
  section8ConcentrationList,
  section8AmountList,
  materialNameList,
} from '@/lib/formItem';
import { SdsSection3 } from '@/views/components/views/dashboard/SdsTableSection3Admin.vue';
import { SdsProduct } from '@/views/components/views/dashboard/SdsTableSection1AdminProduct.vue';
import {
  isNumberAndAlphabetsAndHyphenArray,
  required,
  onlyNumber,
  requiredSelection,
  isFloatOrNull,
} from '@/lib/rule';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  productIndex: {
    type: Number,
    default: 0,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    required: true,
    default: () => [],
  },
  jsohs: {
    type: Array as PropType<Array<SdsSection8JSOH>>,
    required: true,
    default: () => [],
  },
  acgihs: {
    type: Array as PropType<Array<SdsSection8ACGIH>>,
    required: true,
    default: () => [],
  },
  dnelDmels: {
    type: Array as PropType<Array<SdsSection8DNELDMEL>>,
    required: true,
    default: () => [],
  },
});

const isValidNewSection8 = ref<boolean>(false);
const form = ref<any | null>(null);
const expanded = ref<Array<boolean>>([0]);
const modalDeleteAcgih = ref<boolean>(false);
const modalDeleteJsoh = ref<boolean>(false);
const modalDeleteDnelDmel = ref<boolean>(false);
const modalEditAcgih = ref<boolean>(false);
const modalEditJsoh = ref<boolean>(false);
const modalEditDnelDmel = ref<boolean>(false);
const modalRescueAcgih = ref<boolean>(false);
const modalRescueJsoh = ref<boolean>(false);
const modalRescueDnelDmel = ref<boolean>(false);

const section8Index = ref<number>(0);
const newSection8ACGIH = reactive<SdsSection8ACGIH>({...NewSdsSection8ACGIH});
const newSection8JSOH = reactive<SdsSection8JSOH>({...NewSdsSection8JSOH});
const newSection8DNELDMEL = reactive<SdsSection8DNELDMEL>({...NewSdsSection8DNELDMEL});
const updatedSection8ACGIH = reactive<SdsSection8ACGIH>({...NewSdsSection8ACGIH});
const updatedSection8JSOH = reactive<SdsSection8JSOH>({...NewSdsSection8JSOH});
const updatedSection8DNELDMEL = reactive<SdsSection8DNELDMEL>({...NewSdsSection8DNELDMEL});

const newMaterialName = ref<string | FormItem>('');
const materialName = ref<string | FormItem>('');
const newCasList = ref<Array<string>>([]);
const cas = ref<Array<string>>([]);
const type = ref<string>('acgih');
const updatedSection8Type = ref<string>('');

//ACGIH
const category = ref<string>('-');

//JSOH
const categoryConcentration = ref<string>('');
const categoryDust = ref<string>('');
const categoryDustRespirable = ref<string>('');

//DNEL/DMEL
const categoryUser = ref<string>('');
const categoryTerm = ref<string>('');
const categoryDustRoute = ref<string>('');
const categoryMeasurement = ref<string>('');

const concentration = ref<number | null>(null);
const concentrationUnit = ref<string>('ppm');
const concentrationNote = ref<string>('');
const amount = ref<number | null>(null);
const amountUnit = ref<string>('mg/m3');
const amountNote = ref<string>('');

const other = ref<string>('');

const section8AcgihIndex = ref<number>(0);
const section8JsohIndex = ref<number>(0);
const section8DnelDmelIndex = ref<number>(0);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:jsoh', data: SdsSection8JSOH, index: number): void;
  (e: 'update:dnelDmel', data: SdsSection8DNELDMEL, index: number): void;
  (e: 'update:acgih', data: SdsSection8ACGIH, index: number): void;
}>();

const parseSection8Acgih = (item: SdsSection8ACGIH): void => {
  if (!!item.material_list.length) {
    materialName.value = item.material_list[0].material_name
    if (!!item.material_list[0].cas_list.length) {
      cas.value = item.material_list[0].cas_list.map((x) => x.cas_number)
    }
  }

  updatedSection8ACGIH.category = item.category;
  updatedSection8ACGIH.concentration = item.concentration;
  updatedSection8ACGIH.concentration_unit = item.concentration_unit;
  updatedSection8ACGIH.concentration_note = item.concentration_note;
  updatedSection8ACGIH.amount = item.amount;
  updatedSection8ACGIH.amount_unit = item.amount_unit;
  updatedSection8ACGIH.amount_note = item.amount_note;
  updatedSection8ACGIH.other = item.other;
  updatedSection8ACGIH.material_list = item.material_list;
};

const parseSection8Jsoh = (item: SdsSection8JSOH): void => {
  if (!!item.material_list.length) {
    materialName.value = item.material_list[0].material_name
    if (!!item.material_list[0].cas_list.length) {
      cas.value = item.material_list[0].cas_list.map((x) => x.cas_number)
    }
  }

  updatedSection8JSOH.category_dust = item.category_dust;
  updatedSection8JSOH.category_dust_respirable = item.category_dust_respirable;
  updatedSection8JSOH.concentration = item.concentration;
  updatedSection8JSOH.concentration_unit = item.concentration_unit;
  updatedSection8JSOH.concentration_note = item.concentration_note;
  updatedSection8JSOH.amount = item.amount;
  updatedSection8JSOH.amount_unit = item.amount_unit;
  updatedSection8JSOH.amount_note = item.amount_note;
  updatedSection8JSOH.other = item.other;
  updatedSection8JSOH.material_list = item.material_list;
};

const parseSection8DnelDmel = (item: SdsSection8DNELDMEL): void => {
  if (!!item.material_list.length) {
    materialName.value = item.material_list[0].material_name
    if (!!item.material_list[0].cas_list.length) {
      cas.value = item.material_list[0].cas_list.map((x) => x.cas_number)
    }
  }

  updatedSection8DNELDMEL.category_user = item.category_user;
  updatedSection8DNELDMEL.category_term = item.category_term;
  updatedSection8DNELDMEL.category_dust_route = item.category_dust_route;
  updatedSection8DNELDMEL.category_measurement = item.category_measurement;
  updatedSection8DNELDMEL.concentration = item.concentration;
  updatedSection8DNELDMEL.concentration_unit = item.concentration_unit;
  updatedSection8DNELDMEL.concentration_note = item.concentration_note;
  updatedSection8DNELDMEL.amount = item.amount;
  updatedSection8DNELDMEL.amount_unit = item.amount_unit;
  updatedSection8DNELDMEL.amount_note = item.amount_note;
  updatedSection8DNELDMEL.other = item.other;
  updatedSection8DNELDMEL.material_list = item.material_list;
};

const updateNewMaterialName = (e: string | FormItem): void => {
  newMaterialName.value = '';

  newMaterialName.value = e?.value ?? e ?? '';
};

const setNewCas = (e: string | FormItem): void => {
  const materialName = e?.value ?? e ?? '';

  for (const product of props.products) {
    for (const material of product.sds_section3.material_list) {
      if (material.material_name == materialName) {
        for (const cas of material.cas_list) {
          newCasList.value.push(cas.cas_number);
        }
      }
    }
  }
};

const updateNewCas = (e: Array<string | FormItem>): void => {
  newCasList.value.splice(0);

  for (const c of e) {
    newCasList.value.push(c?.value ?? c ?? '');
  }
};

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const clearForm = () => {
  type.value = '';
  newMaterialName.value = '';
  materialName.value = '';
  newCasList.value = [];
  cas.value = [];
  category.value = '-';
  categoryDust.value = '';
  categoryDustRespirable.value = '';
  categoryUser.value = '';
  categoryTerm.value = '';
  categoryDustRoute.value = '';
  categoryMeasurement.value = '';
  concentration.value = null;
  concentrationUnit.value = '';
  concentrationNote.value = '';
  amount.value = null;
  amountUnit.value = '';
  amountNote.value = '';
  other.value = '';
};

const updateMaterialName = (e: text | FormItem) => {
  materialName.value = e?.value ?? e ?? '';
};

const editAcgih = () => {
  const data = structuredClone(props.acgihs);
  
  data[section8AcgihIndex.value].category =  updatedSection8ACGIH.category;
  data[section8AcgihIndex.value].concentration =  updatedSection8ACGIH.concentration;
  data[section8AcgihIndex.value].concentration_unit =  updatedSection8ACGIH.concentration_unit;
  data[section8AcgihIndex.value].concentration_note =  updatedSection8ACGIH.concentration_note;
  data[section8AcgihIndex.value].amount =  updatedSection8ACGIH.amount;
  data[section8AcgihIndex.value].amount_unit =  updatedSection8ACGIH.amount_unit;
  data[section8AcgihIndex.value].amount_note =  updatedSection8ACGIH.amount_note;
  data[section8AcgihIndex.value].other =  updatedSection8ACGIH.other;

  if (!!materialName.value) {
    if (!!updatedSection8ACGIH.material_list.length) {
      data[section8AcgihIndex.value].material_list[0].material_name = materialName.value.value ?? materialName.value;
      data[section8AcgihIndex.value].material_list[0].cas_list = cas.value.map((c) => ({
        id: 0,
        sds_id: '',
        sds_section8_acgih_material_id: 0,
        cas_number: c,
        created_at: DateTime.now().toISO(),
        updated_at: DateTime.now().toISO(),
        deleted_at: null,
      }));
    } else {
      data[section8AcgihIndex.value].material_list.push({
        id: 0,
        sds_id: '',
        sds_section8_acgih_id: 0,
        material_name: materialName.value,
        cas_list: cas.value.map((c) => ({
          id: 0,
          sds_id: '',
          sds_section8_acgih_material_id: 0,
          cas_number: c,
          created_at: DateTime.now().toISO(),
          updated_at: DateTime.now().toISO(),
          deleted_at: null,
        })),
        created_at: DateTime.now().toISO(),
        updated_at: DateTime.now().toISO(),
        deleted_at: null,
      });
    }
  }

  emits('update:acgih', data);
};

const editJsoh = () => {
  const data = structuredClone(props.jsohs);
  
  data[section8JsohIndex.value].category_dust =  updatedSection8JSOH.category_dust;
  data[section8JsohIndex.value].category_dust_respirable =  updatedSection8JSOH.category_dust_respirable;
  data[section8JsohIndex.value].concentration =  updatedSection8JSOH.concentration;
  data[section8JsohIndex.value].concentration_unit =  updatedSection8JSOH.concentration_unit;
  data[section8JsohIndex.value].concentration_note =  updatedSection8JSOH.concentration_note;
  data[section8JsohIndex.value].amount =  updatedSection8JSOH.amount;
  data[section8JsohIndex.value].amount_unit =  updatedSection8JSOH.amount_unit;
  data[section8JsohIndex.value].amount_note =  updatedSection8JSOH.amount_note;
  data[section8JsohIndex.value].other =  updatedSection8JSOH.other;
  
  if (!!materialName.value) {
    if (!!updatedSection8JSOH.material_list.length) {
      data[section8JsohIndex.value].material_list[0].material_name = materialName.value.value ?? materialName.value;
      data[section8JsohIndex.value].material_list[0].cas_list = cas.value.map((c) => ({
        id: 0,
        sds_id: '',
        sds_section8_jsoh_material_id: 0,
        cas_number: c,
        created_at: DateTime.now().toISO(),
        updated_at: DateTime.now().toISO(),
        deleted_at: null,
      }));
    } else {
      data[section8JsohIndex.value].material_list.push({
        id: 0,
        sds_id: '',
        sds_section8_jsoh_id: 0,
        material_name: materialName.value,
        cas_list: cas.value.map((c) => ({
          id: 0,
          sds_id: '',
          sds_section8_jsoh_material_id: 0,
          cas_number: c,
          created_at: DateTime.now().toISO(),
          updated_at: DateTime.now().toISO(),
          deleted_at: null,
        })),
        created_at: DateTime.now().toISO(),
        updated_at: DateTime.now().toISO(),
        deleted_at: null,
      });
    }
  }

  emits('update:jsoh', data);
};

const editDnelDmel = () => {
  const data = structuredClone(props.dnelDmels);
  
  data[section8DnelDmelIndex.value].category_user =  updatedSection8DNELDMEL.category_user;
  data[section8DnelDmelIndex.value].category_term =  updatedSection8DNELDMEL.category_term;
  data[section8DnelDmelIndex.value].category_dust_route =  updatedSection8DNELDMEL.category_dust_route;
  data[section8DnelDmelIndex.value].category_measurement =  updatedSection8DNELDMEL.category_measurement;
  data[section8DnelDmelIndex.value].concentration =  updatedSection8DNELDMEL.concentration;
  data[section8DnelDmelIndex.value].concentration_unit =  updatedSection8DNELDMEL.concentration_unit;
  data[section8DnelDmelIndex.value].concentration_note =  updatedSection8DNELDMEL.concentration_note;
  data[section8DnelDmelIndex.value].amount =  updatedSection8DNELDMEL.amount;
  data[section8DnelDmelIndex.value].amount_unit =  updatedSection8DNELDMEL.amount_unit;
  data[section8DnelDmelIndex.value].amount_note =  updatedSection8DNELDMEL.amount_note;
  data[section8DnelDmelIndex.value].other =  updatedSection8DNELDMEL.other;
  
  if (!!materialName.value) {
    if (!!updatedSection8DNELDMEL.material_list.length) {
      data[section8DnelDmelIndex.value].material_list[0].material_name = materialName.value.value ?? materialName.value;
      data[section8DnelDmelIndex.value].material_list[0].cas_list = cas.value.map((c) => ({
        id: 0,
        sds_id: '',
        sds_section8_dnel_dmel_material_id: 0,
        cas_number: c,
        created_at: DateTime.now().toISO(),
        updated_at: DateTime.now().toISO(),
        deleted_at: null,
      }));
    } else {
      data[section8DnelDmelIndex.value].material_list.push({
        id: 0,
        sds_id: '',
        sds_section8_dnel_dmel_id: 0,
        material_name: materialName.value,
        cas_list: cas.value.map((c) => ({
          id: 0,
          sds_id: '',
          sds_section8_dnel_dmel_material_id: 0,
          cas_number: c,
          created_at: DateTime.now().toISO(),
          updated_at: DateTime.now().toISO(),
          deleted_at: null,
        })),
        created_at: DateTime.now().toISO(),
        updated_at: DateTime.now().toISO(),
        deleted_at: null,
      });
    }
  }

  emits('update:dnelDmel', data);
};

const addACGIH = (): void => {
  const data: Array<SdsSection8ACGIH> = [...props.acgihs];
  const newACGIH: SdsSection8ACGIH = {
    id: 0,
    sds_id: props.products[props.productIndex].sds_id,
    sds_product_id: props.products[props.productIndex].id,
    category: category.value,
    concentration: concentration.value,
    concentration_unit: concentrationUnit.value,
    concentration_note: concentrationNote.value,
    amount: amount.value,
    amount_unit: amountUnit.value,
    amount_note: amountNote.value,
    other: other.value,
    material_list: [],
    created_at: DateTime.now().toISO(),
    updated_at: DateTime.now().toISO(),
    deleted_at: null,
  };
  if (!!newMaterialName.value) {
    newACGIH.material_list.push({
      id: 0,
      sds_id: props.products[props.productIndex].sds_id,
      sds_section8_acgih_id: 0,
      material_name: newMaterialName.value,
      cas_list: [],
      created_at: DateTime.now().toISO(),
      updated_at: DateTime.now().toISO(),
      deleted_at: null,
    });
    if (newCasList.value.length > 0) {
      newACGIH.material_list[0].cas_list = newCasList.value.map((c: string) => {
        return {
          id: 0,
          sds_id: props.products[props.productIndex].sds_id,
          sds_section8_acgih_material_id: 0,
          cas_number: c,
          created_at: DateTime.now().toISO(),
          updated_at: DateTime.now().toISO(),
          deleted_at: null,
        };
      });
    }
  }
  data.push(newACGIH);
  
  emits('update:acgih', data);
};

const addDNELDMEL = (): void => {
  const data: Array<SdsSection8DNELDMEL> = [...props.dnelDmels];
  const newDNELDMEL: SdsSection8DNELDMEL = {
    id: 0,
    sds_id: props.products[props.productIndex].sds_id,
    sds_product_id: props.products[props.productIndex].id,
    category_user: categoryUser.value,
    category_term: categoryTerm.value,
    category_dust_route: categoryDustRoute.value,
    category_measurement: categoryMeasurement.value,
    concentration: concentration.value,
    concentration_unit: concentrationUnit.value,
    concentration_note: concentrationNote.value,
    amount: amount.value,
    amount_unit: amountUnit.value,
    amount_note: amountNote.value,
    other: other.value,
    material_list: [],
    created_at: DateTime.now().toISO(),
    updated_at: DateTime.now().toISO(),
    deleted_at: null,
  };
  if (!!newMaterialName.value) {
    newDNELDMEL.material_list.push({
      id: 0,
      sds_id: props.products[props.productIndex].sds_id,
      sds_section8_dnel_dmel_id: 0,
      material_name: newMaterialName.value,
      cas_list: [],
      created_at: DateTime.now().toISO(),
      updated_at: DateTime.now().toISO(),
      deleted_at: null,
    });
    if (newCasList.value.length > 0) {
      newDNELDMEL.material_list[0].cas_list = newCasList.value.map((c: string) => {
        return {
          id: 0,
          sds_id: props.products[props.productIndex].sds_id,
          sds_section8_dnel_dmel_material_id: 0,
          cas_number: c,
          created_at: DateTime.now().toISO(),
          updated_at: DateTime.now().toISO(),
          deleted_at: null,
        };
      });
    }
  }
  data.push(newDNELDMEL);
  
  emits('update:dnelDmel', data);
};

const addJSOH = () => {
  const data: Array<SdsSection8JSOH> = [...props.jsohs];
  const newJSOH: SdsSection8JSOH = {
    id: 0,
    sds_id: props.products[props.productIndex].sds_id,
    sds_product_id: props.products[props.productIndex].id,
    category_concentration: categoryConcentration.value,
    category_dust: categoryDust.value,
    category_dust_respirable: categoryDustRespirable.value,
    concentration: concentration.value,
    concentration_unit: concentrationUnit.value,
    concentration_note: concentrationNote.value,
    amount: amount.value,
    amount_unit: amountUnit.value,
    amount_note: amountNote.value,
    other: other.value,
    material_list: [],
    created_at: DateTime.now().toISO(),
    updated_at: DateTime.now().toISO(),
    deleted_at: null,
  };
  if (!!newMaterialName.value) {
    newJSOH.material_list.push({
      id: 0,
      sds_id: props.products[props.productIndex].sds_id,
      sds_section8_jsoh_id: 0,
      material_name: newMaterialName.value,
      cas_list: [],
      created_at: DateTime.now().toISO(),
      updated_at: DateTime.now().toISO(),
      deleted_at: null,
    });
    if (!!newCasList.value.length) {
      newJSOH.material_list[0].cas_list = newCasList.value.map((c: string) => {
        return {
          id: 0,
          sds_id: props.products[props.productIndex].sds_id,
          sds_section8_jsoh_material_id: 0,
          cas_number: c,
          created_at: DateTime.now().toISO(),
          updated_at: DateTime.now().toISO(),
          deleted_at: null,
        };
      });
    }
  }

  data.push(newJSOH);
  emits('update:jsoh', data);
};

const deleteAcgihData = (): void => {
  const data = props.acgihs;
  data[section8AcgihIndex.value].deleted_at = DateTime.local().toString();
  data[section8AcgihIndex.value].material_list.forEach((material) => {
    material.deleted_at = DateTime.local().toString();
    material.cas_list.forEach((cas) => {
      cas.deleted_at = DateTime.local().toString();
    });
  });

  emits('update:acgih', data);
};

const deleteJsohData = (): void => {
  const data = props.jsohs;
  data[section8JsohIndex.value].deleted_at = DateTime.local().toString();
  data[section8JsohIndex.value].material_list.forEach((material) => {
    material.deleted_at = DateTime.local().toString();
    material.cas_list.forEach((cas) => {
      cas.deleted_at = DateTime.local().toString();
    });
  });

  emits('update:jsoh', data);
};

const deleteDnelDmelData = (): void => {
  const data = props.dnelDmels;
  data[section8DnelDmelIndex.value].deleted_at = DateTime.local().toString();
  data[section8DnelDmelIndex.value].material_list.forEach((material) => {
    material.deleted_at = DateTime.local().toString();
    material.cas_list.forEach((cas) => {
      cas.deleted_at = DateTime.local().toString();
    });
  });

  emits('update:dnelDmel', data);
};

const rescueAcgihData = (): void => {
  const data = props.acgihs;
  data[section8AcgihIndex.value].deleted_at = null;
  data[section8AcgihIndex.value].material_list.forEach((material) => {
    material.deleted_at = null;
    material.cas_list.forEach((cas) => {
      cas.deleted_at = null;
    });
  });

  emits('update:acgih', data);
};

const rescueJsohData = (): void => {
  const data = props.jsohs;
  data[section8JsohIndex.value].deleted_at = null;
  data[section8JsohIndex.value].material_list.forEach((material) => {
    material.deleted_at = null;
    material.cas_list.forEach((cas) => {
      cas.deleted_at = null;
    });
  });

  emits('update:jsoh', data);
};

const rescueDnelDmelData = (): void => {
  const data = props.dnelDmels;
  data[section8DnelDmelIndex.value].deleted_at = null;
  data[section8DnelDmelIndex.value].material_list.forEach((material) => {
    material.deleted_at = null;
    material.cas_list.forEach((cas) => {
      cas.deleted_at = null;
    });
  });

  emits('update:dnelDmel', data);
};

const openDeleteAcgihModal = (): void => {
  modalDeleteAcgih.value = true;
};

const closeDeleteAcgihModal = (): void => {
  modalDeleteAcgih.value = false;
};

const openDeleteJsohModal = (): void => {
  modalDeleteJsoh.value = true;
};

const closeDeleteJsohModal = (): void => {
  modalDeleteJsoh.value = false;
};

const openDeleteDnelDmelModal = (): void => {
  modalDeleteDnelDmel.value = true;
};

const closeDeleteDnelDmelModal = (): void => {
  modalDeleteDnelDmel.value = false;
};

const openEditAcgihModal = (): void => {
  modalEditAcgih.value = true;
};

const closeEditAcgihModal = (): void => {
  modalEditAcgih.value = false;
};

const openEditJsohModal = (): void => {
  modalEditJsoh.value = true;
};

const closeEditJsohModal = (): void => {
  modalEditJsoh.value = false;
};

const openEditDnelDmelModal = (): void => {
  modalEditDnelDmel.value = true;
};

const closeEditDnelDmelModal = (): void => {
  modalEditDnelDmel.value = false;
};

const openRescueAcgihModal = (): void => {
  modalRescueAcgih.value = true;
};

const closeRescueAcgihModal = (): void => {
  modalRescueAcgih.value = false;
};

const openRescueJsohModal = (): void => {
  modalRescueJsoh.value = true;
};

const closeRescueJsohModal = (): void => {
  modalRescueJsoh.value = false;
};

const openRescueDnelDmelModal = (): void => {
  modalRescueDnelDmel.value = true;
};

const closeRescueDnelDmelModal = (): void => {
  modalRescueDnelDmel.value = false;
};

const updateConcentration = (e: string | null): void => {
  if (e === '') {
    concentration.value = null;
    return;
  }

  concentration.value = Number(e);
};

const materialFormItems = computed((): Array<FormItem> => {
  const material_names: Array<FormItem> = [...materialNameList];

  for (const product of props.products) {
    for (const material of product.sds_section3.material_list) {
      material_names.push({
        text: material.material_name,
        value: material.material_name,
      });
    }
  }

  return material_names;
});

const casFormItems = computed((): Array<FormItem> => {
  const name = newMaterialName.value?.value ?? newMaterialName.value;
  const materialList: Array<SdsSection3Material> = [];
  for (const product of props.products) {
    for (const material of product.sds_section3.material_list) {
      if (material.material_name === name) {
        materialList.push(material);
      }
    }
  }

  const casList: Array<FormItem> = [];
  for (const material of materialList) {
    for (const cas of material.cas_list) {
      casList.push({
        text: cas.cas_number,
        value: cas.cas_number,
      });
    }
  }
  return casList;
});

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
