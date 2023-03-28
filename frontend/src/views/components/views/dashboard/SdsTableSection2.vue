<template>
  <v-form
    class="sds-table-section2"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="content-item-title col-4">爆発物</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsBombList"
              :value="explosivesValue"
              @change="updateExplosives"
              :rules="[requiredSelection]"
              name="explosives"
              label="爆発物(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">可燃性ガス</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsFlammableGasesList"
              :value="flammableGasesValue"
              @change="updateFlammableGases"
              :rules="[requiredSelection]"
              name="flammableGases"
              label="可燃性ガス(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">エアゾール</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsAerosolsList"
              :value="aerosolsValue"
              @change="updateAerosols"
              :rules="[requiredSelection]"
              name="aerosols"
              label="エアゾール(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">酸化性ガス</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsOxidizingGasesList"
              :value="oxidizingGasesValue"
              @change="updateOxidizingGases"
              :rules="[requiredSelection]"
              name="oxidizingGases"
              label="酸化性ガス(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">高圧ガス</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsGasesUnderPressureList"
              :value="gasesUnderPressureValue"
              @change="updateGasesUnderPressure"
              :rules="[requiredSelection]"
              name="gasesUnderPressure"
              label="高圧ガス(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">引火性液体</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsFlammableLiquidsList"
              :value="flammableLiquidsValue"
              @change="updateFlammableLiquids"
              :rules="[requiredSelection]"
              name="flammableLiquids"
              label="引火性液体(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">可燃性固体</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsFlammableSolidsList"
              :value="flammableSolidsValue"
              @change="updateFlammableSolids"
              :rules="[requiredSelection]"
              name="flammableSolids"
              label="可燃性固体(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">自己反応性化学品</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsSelfReactiveList"
              :value="selfReactiveValue"
              @change="updateSelfReactive"
              :rules="[requiredSelection]"
              name="selfReactive"
              label="自己反応性化学品(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">自然発火性液体</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsPyrophoricLiquidsList"
              :value="pyrophoricLiquidsValue"
              @change="updatePyrophoricLiquids"
              :rules="[requiredSelection]"
              name="pyrophoricLiquids"
              label="自然発火性液体(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">自然発火性固体</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsPyrophoricSolidsList"
              :value="pyrophoricSolidsValue"
              @change="updatePyrophoricSolids"
              :rules="[requiredSelection]"
              name="pyrophoricSolids"
              label="自然発火性固体(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">自己発熱性化学品</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsSelfHeatingList"
              :value="selfHeatingValue"
              @change="updateSelfHeating"
              :rules="[requiredSelection]"
              name="selfHeating"
              label="自己発熱性化学品(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">水反応可燃性化学品</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsSubstancesAndMixturesList"
              :value="substancesAndMixturesValue"
              @change="updateSubstancesAndMixtures"
              :rules="[requiredSelection]"
              name="substancesAndMixtures"
              label="水反応可燃性化学品(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">酸化性液体</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsOxidizingLiquidsList"
              :value="oxidizingLiquidsValue"
              @change="updateOxidizingLiquids"
              :rules="[requiredSelection]"
              name="oxidizingLiquids"
              label="酸化性液体(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">酸化性固体</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsOxidizingSolidsList"
              :value="oxidizingSolidsValue"
              @change="updateOxidizingSolids"
              :rules="[requiredSelection]"
              name="oxidizingSolids"
              label="酸化性固体(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">有機過酸化物</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsOrganicPeroxidesList"
              :value="organicPeroxidesValue"
              @change="updateOrganicPeroxides"
              :rules="[requiredSelection]"
              name="organicPeroxides"
              label="有機過酸化物(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">金属腐食性化学品</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsCorrosiveToMetalsList"
              :value="corrosiveToMetalsValue"
              @change="updateCorrosiveToMetals"
              :rules="[requiredSelection]"
              name="corrosiveToMetals"
              label="金属腐食性化学品(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">鈍性化爆発物</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsDesensitizedExplosivesList"
              :value="desensitizedExplosivesValue"
              @change="updateDesensitizedExplosives"
              :rules="[requiredSelection]"
              name="desensitizedExplosives"
              label="鈍性化爆発物(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">急性毒性（経口）</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsAcuteToxicityOralList"
              :value="acuteToxicityOralValue"
              @change="updateAcuteToxicityOral"
              :rules="[requiredSelection]"
              name="acuteToxicityOral"
              label="急性毒性（経口）(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">急性毒性（経皮）</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsAcuteToxicityDermalList"
              :value="acuteToxicityDermalValue"
              @change="updateAcuteToxicityDermal"
              :rules="[requiredSelection]"
              name="acuteToxicityDermal"
              label="急性毒性（経皮）(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">急性毒性（吸入：ガス）</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsAcuteToxicityInhalationGasesList"
              :value="acuteToxicityInhalationGasesValue"
              @change="updateAcuteToxicityInhalationGases"
              :rules="[requiredSelection]"
              name="acuteToxicityInhalationGases"
              label="急性毒性（吸入：ガス）(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">急性毒性（吸入：蒸気）</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsAcuteToxicityInhalationVapoursList"
              :value="acuteToxicityInhalationVapoursValue"
              @change="updateAcuteToxicityInhalationVapours"
              :rules="[requiredSelection]"
              name="acuteToxicityInhalationVapours"
              label="急性毒性（吸入：蒸気）(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">急性毒性（吸入：粉塵）</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsAcuteToxicityInhalationDustsList"
              :value="acuteToxicityInhalationDustsValue"
              @change="updateAcuteToxicityInhalationDusts"
              :rules="[requiredSelection]"
              name="acuteToxicityInhalationDusts"
              label="急性毒性（吸入：粉塵）(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">急性毒性（吸入：ミスト）</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsAcuteToxicityInhalationMistsList"
              :value="acuteToxicityInhalationMistsValue"
              @change="updateAcuteToxicityInhalationMists"
              :rules="[requiredSelection]"
              name="acuteToxicityInhalationMists"
              label="急性毒性（吸入：ミスト）(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">皮膚腐食性／刺激性</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsSkinCorrosionIrritationList"
              :value="skinCorrosionIrritationValue"
              @change="updateSkinCorrosionIrritation"
              :rules="[requiredSelection]"
              name="skinCorrosionIrritation"
              label="皮膚腐食性／刺激性(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            眼に対する重篤な損傷性／眼刺激性
          </td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsSeriousEyeDamageIrritationList"
              :value="seriousEyeDamageIrritationValue"
              @change="updateSeriousEyeDamageIrritation"
              :rules="[requiredSelection]"
              name="seriousEyeDamageIrritation"
              label="眼に対する重篤な損傷性／眼刺激性(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">呼吸器感作性</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsRespiratorySensitizationList"
              :value="respiratorySensitizationValue"
              @change="updateRespiratorySensitization"
              :rules="[requiredSelection]"
              name="respiratorySensitization"
              label="呼吸器感作性(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">皮膚感作性</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsSkinSensitizationList"
              :value="skinSensitizationValue"
              @change="updateSkinSensitization"
              :rules="[requiredSelection]"
              name="skinSensitization"
              label="皮膚感作性(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">生殖細胞変異原性</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsGermCellMutagenicityList"
              :value="germCellMutagenicityValue"
              @change="updateGermCellMutagenicity"
              :rules="[requiredSelection]"
              name="germCellMutagenicity"
              label="生殖細胞変異原性(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">発がん性</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsCarcinogenicityList"
              :value="carcinogenicityValue"
              @change="updateCarcinogenicity"
              :rules="[requiredSelection]"
              name="carcinogenicity"
              label="発がん性(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">生殖毒性</td>
          <td>
            <v-row v-for="(toxicity, i) in reproductiveToxicities">
              <v-col
                cols="1"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="deleteReproductiveToxicities(i)"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :readonly="!isEditing"
                  :items="section2GhsReproductiveToxicitiesList"
                  :value="reproductiveToxicitiesValue(toxicity.text)"
                  @change="
                    updateReproductiveToxicities(
                      $event,
                      reproductiveHazardsValue(toxicity.text),
                      i
                    )
                  "
                  :rules="[required]"
                  name="reproductiveToxicity"
                  label="生殖毒性"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                >
                  <template v-slot:selection="comboboxActivator">
                    <v-tooltip bottom>
                      <template v-slot:activator="tooltipActivator">
                        <v-chip
                          v-bind="{
                            ...comboboxActivator.attrs,
                            ...tooltipActivator.attrs,
                          }"
                          v-on="tooltipActivator.on"
                          :input-value="comboboxActivator.selected"
                          small
                          :readonly="!isEditing"
                        >
                          <span>
                            {{ comboboxActivator.item }}
                          </span>
                        </v-chip>
                      </template>
                      <span>{{ comboboxActivator.item }}</span>
                    </v-tooltip>
                  </template>
                </v-combobox>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :readonly="!isEditing"
                  :items="section2GhsReproductiveHazardsList"
                  :value="reproductiveHazardsValue(toxicity.text)"
                  @change="
                    updateReproductiveHazards(
                      $event,
                      reproductiveToxicitiesValue(toxicity.text),
                      i
                    )
                  "
                  :rules="[requiredSelection]"
                  name="specificTargetOrganToxicityRepeatedExposureHazard"
                  label="危険有害性情報(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                  multiple
                  deletable-chips
                >
                  <template v-slot:selection="comboboxActivator">
                    <v-tooltip bottom>
                      <template v-slot:activator="tooltipActivator">
                        <v-chip
                          v-bind="{
                            ...comboboxActivator.attrs,
                            ...tooltipActivator.attrs,
                          }"
                          v-on="tooltipActivator.on"
                          :input-value="comboboxActivator.selected"
                          small
                          :close="isEditing"
                          :readonly="!isEditing"
                          @click:close="
                            comboboxActivator.parent.selectItem(
                              comboboxActivator.item
                            )
                          "
                        >
                          <span>
                            {{ comboboxActivator.item }}
                          </span>
                        </v-chip>
                      </template>
                      <span>{{ comboboxActivator.item }}</span>
                    </v-tooltip>
                  </template>
                </v-combobox>
              </v-col>
            </v-row>
            <v-row>
              <v-col
                cols="12"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn
                  fab
                  color="primary"
                  x-small
                  @click="addReproductiveToxicities"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-col>
            </v-row>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            特定標的臓器・全身毒性（単回ばく露）
          </td>
          <td>
            <v-row
              v-for="(
                exposure, i
              ) in specificTargetOrganToxicitySingleExposures"
            >
              <v-col
                cols="1"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="deleteSpecificTargetOrganToxicitySingleExposures(i)"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :readonly="!isEditing"
                  :items="
                    section2GhsSpecificTargetOrganToxicitySingleExposuresList
                  "
                  :value="
                    specificTargetOrganToxicitySingleExposuresValue(
                      exposure.text
                    )
                  "
                  @change="
                    updateSpecificTargetOrganToxicitySingleExposures(
                      $event,
                      specificTargetOrganToxicitySingleExposuresHazardsValue(
                        exposure.text
                      ),
                      i
                    )
                  "
                  :rules="[required]"
                  name="specificTargetOrganToxicitySingleExposures"
                  label="特定標的臓器・全身毒性（単回曝露）"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                >
                  <template v-slot:selection="comboboxActivator">
                    <v-tooltip bottom>
                      <template v-slot:activator="tooltipActivator">
                        <v-chip
                          v-bind="{
                            ...comboboxActivator.attrs,
                            ...tooltipActivator.attrs,
                          }"
                          v-on="tooltipActivator.on"
                          :input-value="comboboxActivator.selected"
                          small
                          :readonly="!isEditing"
                        >
                          <span>
                            {{ comboboxActivator.item }}
                          </span>
                        </v-chip>
                      </template>
                      <span>{{ comboboxActivator.item }}</span>
                    </v-tooltip>
                  </template>
                </v-combobox>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :readonly="!isEditing"
                  :items="
                    section2GhsSpecificTargetOrganToxicitySingleHazardsList
                  "
                  :value="
                    specificTargetOrganToxicitySingleExposuresHazardsValue(
                      exposure.text
                    )
                  "
                  @change="
                    updateSpecificTargetOrganToxicitySingleExposuresHazards(
                      $event,
                      specificTargetOrganToxicitySingleExposuresValue(
                        exposure.text
                      ),
                      i
                    )
                  "
                  :rules="[requiredSelection]"
                  name="specificTargetOrganToxicityRepeatedExposureHazard"
                  label="危険有害性情報(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                  multiple
                  deletable-chips
                >
                  <template v-slot:selection="comboboxActivator">
                    <v-tooltip bottom>
                      <template v-slot:activator="tooltipActivator">
                        <v-chip
                          v-bind="{
                            ...comboboxActivator.attrs,
                            ...tooltipActivator.attrs,
                          }"
                          v-on="tooltipActivator.on"
                          :input-value="comboboxActivator.selected"
                          small
                          :close="isEditing"
                          :readonly="!isEditing"
                          @click:close="
                            comboboxActivator.parent.selectItem(
                              comboboxActivator.item
                            )
                          "
                        >
                          <span>
                            {{ comboboxActivator.item }}
                          </span>
                        </v-chip>
                      </template>
                      <span>{{ comboboxActivator.item }}</span>
                    </v-tooltip>
                  </template>
                </v-combobox>
              </v-col>
            </v-row>
            <v-row>
              <v-col
                cols="12"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn
                  fab
                  color="primary"
                  x-small
                  @click="addSpecificTargetOrganToxicitySingleExposures"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-col>
            </v-row>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            特定標的臓器・全身毒性（反復ばく露）
          </td>
          <td>
            <v-row
              v-for="(
                exposure, i
              ) in specificTargetOrganToxicityRepeatedExposures"
            >
              <v-col
                cols="1"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="deleteSpecificTargetOrganToxicityRepeatedExposures(i)"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :readonly="!isEditing"
                  :items="
                    section2GhsSpecificTargetOrganToxicityRepeatedExposuresList
                  "
                  :value="
                    specificTargetOrganToxicityRepeatedExposuresValue(
                      exposure.text
                    )
                  "
                  @change="
                    updateSpecificTargetOrganToxicityRepeatedExposures(
                      $event,
                      specificTargetOrganToxicityRepeatedExposuresHazardsValue(
                        exposure.text
                      ),
                      i
                    )
                  "
                  :rules="[required]"
                  name="specificTargetOrganToxicityRepeatedExposures"
                  label="特定標的臓器・全身毒性（反復曝露）"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                >
                  <template v-slot:selection="comboboxActivator">
                    <v-tooltip bottom>
                      <template v-slot:activator="tooltipActivator">
                        <v-chip
                          v-bind="{
                            ...comboboxActivator.attrs,
                            ...tooltipActivator.attrs,
                          }"
                          v-on="tooltipActivator.on"
                          :input-value="comboboxActivator.selected"
                          small
                          :readonly="!isEditing"
                        >
                          <span>
                            {{ comboboxActivator.item }}
                          </span>
                        </v-chip>
                      </template>
                      <span>{{ comboboxActivator.item }}</span>
                    </v-tooltip>
                  </template>
                </v-combobox>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :readonly="!isEditing"
                  :items="
                    section2GhsSpecificTargetOrganToxicityRepeatedHazardsList
                  "
                  :value="
                    specificTargetOrganToxicityRepeatedExposuresHazardsValue(
                      exposure.text
                    )
                  "
                  @change="
                    updateSpecificTargetOrganToxicityRepeatedExposuresHazards(
                      $event,
                      specificTargetOrganToxicityRepeatedExposuresValue(
                        exposure.text
                      ),
                      i
                    )
                  "
                  :rules="[requiredSelection]"
                  name="specificTargetOrganToxicityRepeatedExposureHazard"
                  label="危険有害性情報(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                  multiple
                  deletable-chips
                >
                  <template v-slot:selection="comboboxActivator">
                    <v-tooltip bottom>
                      <template v-slot:activator="tooltipActivator">
                        <v-chip
                          v-bind="{
                            ...comboboxActivator.attrs,
                            ...tooltipActivator.attrs,
                          }"
                          v-on="tooltipActivator.on"
                          :input-value="comboboxActivator.selected"
                          small
                          :close="isEditing"
                          :readonly="!isEditing"
                          @click:close="
                            comboboxActivator.parent.selectItem(
                              comboboxActivator.item
                            )
                          "
                        >
                          <span>
                            {{ comboboxActivator.item }}
                          </span>
                        </v-chip>
                      </template>
                      <span>{{ comboboxActivator.item }}</span>
                    </v-tooltip>
                  </template>
                </v-combobox>
              </v-col>
            </v-row>
            <v-row>
              <v-col
                cols="12"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn
                  fab
                  color="primary"
                  x-small
                  @click="addSpecificTargetOrganToxicityRepeatedExposureHazard"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-col>
            </v-row>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">誤えん有害性</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsAspirationHazardList"
              :value="aspirationHazardValue"
              @change="updateAspirationHazard"
              :rules="[requiredSelection]"
              name="aspirationHazard"
              label="誤えん有害性(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">水生環境有害性　短期（急性）</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsHazardousToTheAquaticEnvironmentAcuteList"
              :value="hazardousToTheAquaticEnvironmentAcuteValue"
              @change="updateHazardousToTheAquaticEnvironmentAcute"
              :rules="[requiredSelection]"
              name="hazardousToTheAquaticEnvironmentAcute"
              label="水生環境有害性 短期（急性）(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">水生環境有害性　長期（慢性）</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsHazardousToTheAquaticEnvironmentLongTermList"
              :value="hazardousToTheAquaticEnvironmentLongTermValue"
              @change="updateHazardousToTheAquaticEnvironmentLongTerm"
              :rules="[requiredSelection]"
              name="hazardousToTheAquaticEnvironmentLongTerm"
              label="水生環境有害性 長期（慢性）(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">オゾン層への有害性</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section2GhsHazardousToTheOzoneLayerList"
              :value="hazardousToTheOzoneLayerValue"
              @change="updateHazardousToTheOzoneLayer"
              :rules="[requiredSelection]"
              name="hazardousToTheOzoneLayer"
              label="オゾン層への有害性(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </v-form>
</template>

<script setup lang="ts">
import { computed, onMounted, PropType, ref, watch, onUpdated } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import {
  section2GhsAcuteToxicityDermalList,
  section2GhsAcuteToxicityInhalationDustsList,
  section2GhsAcuteToxicityInhalationGasesList,
  section2GhsAcuteToxicityInhalationMistsList,
  section2GhsAcuteToxicityInhalationVapoursList,
  section2GhsAcuteToxicityOralList,
  section2GhsAerosolsList,
  section2GhsAspirationHazardList,
  section2GhsBombList,
  section2GhsCarcinogenicityList,
  section2GhsCorrosiveToMetalsList,
  section2GhsDesensitizedExplosivesList,
  section2GhsFlammableGasesList,
  section2GhsFlammableLiquidsList,
  section2GhsFlammableSolidsList,
  section2GhsGasesUnderPressureList,
  section2GhsGermCellMutagenicityList,
  section2GhsHazardousToTheAquaticEnvironmentAcuteList,
  section2GhsHazardousToTheAquaticEnvironmentLongTermList,
  section2GhsHazardousToTheOzoneLayerList,
  section2GhsOrganicPeroxidesList,
  section2GhsOxidizingGasesList,
  section2GhsOxidizingLiquidsList,
  section2GhsOxidizingSolidsList,
  section2GhsPyrophoricLiquidsList,
  section2GhsPyrophoricSolidsList,
  section2GhsReproductiveHazardsList,
  section2GhsReproductiveToxicitiesList,
  section2GhsRespiratorySensitizationList,
  section2GhsSelfHeatingList,
  section2GhsSelfReactiveList,
  section2GhsSeriousEyeDamageIrritationList,
  section2GhsSkinCorrosionIrritationList,
  section2GhsSkinSensitizationList,
  section2GhsSpecificTargetOrganToxicityRepeatedExposuresList,
  section2GhsSpecificTargetOrganToxicityRepeatedHazardsList,
  section2GhsSpecificTargetOrganToxicitySingleExposuresList,
  section2GhsSpecificTargetOrganToxicitySingleHazardsList,
  section2GhsSubstancesAndMixturesList,
} from '@/lib/formItem';
import { required, requiredSelection } from '@/lib/rule';

export interface ReproductiveToxicity {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface ToxicitySingleExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface ToxicityRepeatedExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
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
  isEditing: {
    type: Boolean,
    default: false,
  },
});
const isValid = ref<boolean>(false);
const hint = '|(半角バーティカルバー)区切りでCSV出力時に複数の値を保持できます';

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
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
  (e: 'update:aspirationHazard', data: string): void;
  (e: 'update:hazardousToTheAquaticEnvironmentAcute', data: string): void;
  (e: 'update:hazardousToTheAquaticEnvironmentLongTerm', data: string): void;
  (e: 'update:hazardousToTheOzoneLayer', data: string): void;
}>();

const form = ref<any | null>(null);

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const explosivesValue = computed(() => {
  let list = props.explosives.split('|');

  return list.filter((x) => x !== '');
});

const updateExplosives = (e: Array<string | FormItem>) => {
  emits(
    'update:explosives',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const flammableGasesValue = computed(() => {
  let list = props.flammableGases.split('|');

  return list.filter((x) => x !== '');
});

const updateFlammableGases = (e: Array<string | FormItem>) => {
  emits(
    'update:flammableGases',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const aerosolsValue = computed(() => {
  let list = props.aerosols.split('|');

  return list.filter((x) => x !== '');
});

const updateAerosols = (e: Array<string | FormItem>) => {
  emits(
    'update:aerosols',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const oxidizingGasesValue = computed(() => {
  let list = props.oxidizingGases.split('|');

  return list.filter((x) => x !== '');
});

const updateOxidizingGases = (e: Array<string | FormItem>) => {
  emits(
    'update:oxidizingGases',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const gasesUnderPressureValue = computed(() => {
  let list = props.gasesUnderPressure.split('|');

  return list.filter((x) => x !== '');
});

const updateGasesUnderPressure = (e: Array<string | FormItem>) => {
  emits(
    'update:gasesUnderPressure',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const flammableLiquidsValue = computed(() => {
  let list = props.flammableLiquids.split('|');

  return list.filter((x) => x !== '');
});

const updateFlammableLiquids = (e: Array<string | FormItem>) => {
  emits(
    'update:flammableLiquids',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const flammableSolidsValue = computed(() => {
  let list = props.flammableSolids.split('|');

  return list.filter((x) => x !== '');
});

const updateFlammableSolids = (e: Array<string | FormItem>) => {
  emits(
    'update:flammableSolids',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const selfReactiveValue = computed(() => {
  let list = props.selfReactive.split('|');

  return list.filter((x) => x !== '');
});

const updateSelfReactive = (e: Array<string | FormItem>) => {
  emits(
    'update:selfReactive',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const pyrophoricLiquidsValue = computed(() => {
  let list = props.pyrophoricLiquids.split('|');

  return list.filter((x) => x !== '');
});

const updatePyrophoricLiquids = (e: Array<string | FormItem>) => {
  emits(
    'update:pyrophoricLiquids',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const pyrophoricSolidsValue = computed(() => {
  let list = props.pyrophoricSolids.split('|');

  return list.filter((x) => x !== '');
});

const updatePyrophoricSolids = (e: Array<string | FormItem>) => {
  emits(
    'update:pyrophoricSolids',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const selfHeatingValue = computed(() => {
  let list = props.selfHeating.split('|');

  return list.filter((x) => x !== '');
});

const updateSelfHeating = (e: Array<string | FormItem>) => {
  emits(
    'update:selfHeating',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const substancesAndMixturesValue = computed(() => {
  let list = props.substancesAndMixtures.split('|');

  return list.filter((x) => x !== '');
});

const updateSubstancesAndMixtures = (e: Array<string | FormItem>) => {
  emits(
    'update:substancesAndMixtures',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const oxidizingLiquidsValue = computed(() => {
  let list = props.oxidizingLiquids.split('|');

  return list.filter((x) => x !== '');
});

const updateOxidizingLiquids = (e: Array<string | FormItem>) => {
  emits(
    'update:oxidizingLiquids',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const oxidizingSolidsValue = computed(() => {
  let list = props.oxidizingSolids.split('|');

  return list.filter((x) => x !== '');
});

const updateOxidizingSolids = (e: Array<string | FormItem>) => {
  emits(
    'update:oxidizingSolids',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const organicPeroxidesValue = computed(() => {
  let list = props.organicPeroxides.split('|');

  return list.filter((x) => x !== '');
});

const updateOrganicPeroxides = (e: Array<string | FormItem>) => {
  emits(
    'update:organicPeroxides',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const corrosiveToMetalsValue = computed(() => {
  let list = props.corrosiveToMetals.split('|');

  return list.filter((x) => x !== '');
});

const updateCorrosiveToMetals = (e: Array<string | FormItem>) => {
  emits(
    'update:corrosiveToMetals',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const desensitizedExplosivesValue = computed(() => {
  let list = props.desensitizedExplosives.split('|');

  return list.filter((x) => x !== '');
});

const updateDesensitizedExplosives = (e: Array<string | FormItem>) => {
  emits(
    'update:desensitizedExplosives',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const acuteToxicityOralValue = computed(() => {
  let list = props.acuteToxicityOral.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityOral = (e: Array<string | FormItem>) => {
  emits(
    'update:acuteToxicityOral',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const acuteToxicityDermalValue = computed(() => {
  let list = props.acuteToxicityDermal.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityDermal = (e: Array<string | FormItem>) => {
  emits(
    'update:acuteToxicityDermal',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const acuteToxicityInhalationGasesValue = computed(() => {
  let list = props.acuteToxicityInhalationGases.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityInhalationGases = (e: Array<string | FormItem>) => {
  emits(
    'update:acuteToxicityInhalationGases',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const acuteToxicityInhalationVapoursValue = computed(() => {
  let list = props.acuteToxicityInhalationVapours.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityInhalationVapours = (e: Array<string | FormItem>) => {
  emits(
    'update:acuteToxicityInhalationVapours',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const acuteToxicityInhalationDustsValue = computed(() => {
  let list = props.acuteToxicityInhalationDusts.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityInhalationDusts = (e: Array<string | FormItem>) => {
  emits(
    'update:acuteToxicityInhalationDusts',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const acuteToxicityInhalationMistsValue = computed(() => {
  let list = props.acuteToxicityInhalationMists.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityInhalationMists = (e: Array<string | FormItem>) => {
  emits(
    'update:acuteToxicityInhalationMists',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const skinCorrosionIrritationValue = computed(() => {
  let list = props.skinCorrosionIrritation.split('|');

  return list.filter((x) => x !== '');
});

const updateSkinCorrosionIrritation = (e: Array<string | FormItem>) => {
  emits(
    'update:skinCorrosionIrritation',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const seriousEyeDamageIrritationValue = computed(() => {
  let list = props.seriousEyeDamageIrritation.split('|');

  return list.filter((x) => x !== '');
});

const updateSeriousEyeDamageIrritation = (e: Array<string | FormItem>) => {
  emits(
    'update:seriousEyeDamageIrritation',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const respiratorySensitizationValue = computed(() => {
  let list = props.respiratorySensitization.split('|');

  return list.filter((x) => x !== '');
});

const updateRespiratorySensitization = (e: Array<string | FormItem>) => {
  emits(
    'update:respiratorySensitization',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const skinSensitizationValue = computed(() => {
  let list = props.skinSensitization.split('|');

  return list.filter((x) => x !== '');
});

const updateSkinSensitization = (e: Array<string | FormItem>) => {
  emits(
    'update:skinSensitization',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const germCellMutagenicityValue = computed(() => {
  let list = props.germCellMutagenicity.split('|');

  return list.filter((x) => x !== '');
});

const updateGermCellMutagenicity = (e: Array<string | FormItem>) => {
  emits(
    'update:germCellMutagenicity',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const carcinogenicityValue = computed(() => {
  let list = props.carcinogenicity.split('|');

  return list.filter((x) => x !== '');
});

const updateCarcinogenicity = (e: Array<string | FormItem>) => {
  emits(
    'update:carcinogenicity',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const aspirationHazardValue = computed(() => {
  let list = props.aspirationHazard.split('|');

  return list.filter((x) => x !== '');
});

const updateAspirationHazard = (e: Array<string | FormItem>) => {
  emits(
    'update:aspirationHazard',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const hazardousToTheAquaticEnvironmentAcuteValue = computed(() => {
  let list = props.hazardousToTheAquaticEnvironmentAcute.split('|');

  return list.filter((x) => x !== '');
});

const updateHazardousToTheAquaticEnvironmentAcute = (
  e: Array<string | FormItem>
) => {
  emits(
    'update:hazardousToTheAquaticEnvironmentAcute',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const hazardousToTheAquaticEnvironmentLongTermValue = computed(() => {
  let list = props.hazardousToTheAquaticEnvironmentLongTerm.split('|');

  return list.filter((x) => x !== '');
});

const updateHazardousToTheAquaticEnvironmentLongTerm = (
  e: Array<string | FormItem>
) => {
  emits(
    'update:hazardousToTheAquaticEnvironmentLongTerm',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const hazardousToTheOzoneLayerValue = computed(() => {
  let list = props.hazardousToTheOzoneLayer.split('|');

  return list.filter((x) => x !== '');
});

const updateHazardousToTheOzoneLayer = (e: Array<string | FormItem>) => {
  emits(
    'update:hazardousToTheOzoneLayer',
    String(e.map((v) => (typeof v === 'string' ? v : v.value)).join('|'))
  );
};

const reproductiveToxicitiesValue = (value: string): string => {
  return value.split('(')[0];
};

const reproductiveHazardsValue = (value: string): Array<string> => {
  const pattern = /\(.*\)/g;
  const result = value.match(pattern);
  if (!result) return [];

  // (xxxx|xxxx|xxxx)の最初と最後の()を削除して、|で分割
  const hazards = result[0].slice(1).slice(0, -1).split('|');
  if (!hazards.length || hazards[0] == '') return [];

  return hazards;
};

const updateReproductiveToxicities = (
  e: string | FormItem,
  hazardList: Array<string>,
  i: number
) => {
  const data = [...props.reproductiveToxicities];
  let hazards = hazardList.length ? `(${hazardList.join('|')})` : '';

  if (typeof e === 'string') {
    data[i].text = `${e}${hazards}`;
  } else {
    data[i].text = `${e.value}${hazards}`;
  }

  emits('update:reproductiveToxicities', data);
};

const deleteReproductiveToxicities = (i: number) => {
  let data = [...props.reproductiveToxicities];

  data.splice(i, 1);

  emits('update:reproductiveToxicities', data);
};

const updateReproductiveHazards = (
  e: Array<string | FormItem>,
  toxicity: string,
  i: number
) => {
  let data = [...props.reproductiveToxicities];
  let hazards = '';
  if (e.length) {
    hazards = `(${e
      .map((v) => (typeof v === 'string' ? v : v.value))
      .join('|')})`;
  }
  data[i].text = `${toxicity}${hazards}`;

  emits('update:reproductiveToxicities', data);
};

const specificTargetOrganToxicitySingleExposuresValue = (
  value: string
): string => {
  return value.split('(')[0];
};

const specificTargetOrganToxicitySingleExposuresHazardsValue = (
  value: string
): Array<string> => {
  const pattern = /\(.*\)/g;
  const result = value.match(pattern);
  if (!result) return [];

  // (xxxx|xxxx|xxxx)の最初と最後の()を削除して、|で分割
  const hazards = result[0].slice(1).slice(0, -1).split('|');
  if (!hazards.length || hazards[0] == '') return [];

  return hazards;
};

const updateSpecificTargetOrganToxicitySingleExposures = (
  e: string | FormItem,
  hazardList: Array<string>,
  i: number
) => {
  const data = [...props.specificTargetOrganToxicitySingleExposures];
  let hazards = hazardList.length ? `(${hazardList.join('|')})` : '';

  if (typeof e === 'string') {
    data[i].text = `${e}${hazards}`;
  } else {
    data[i].text = `${e.value}${hazards}`;
  }

  emits('update:specificTargetOrganToxicitySingleExposures', data);
};

const deleteSpecificTargetOrganToxicitySingleExposures = (i: number) => {
  let data = [...props.specificTargetOrganToxicitySingleExposures];

  data.splice(i, 1);

  emits('update:specificTargetOrganToxicitySingleExposures', data);
};

const updateSpecificTargetOrganToxicitySingleExposuresHazards = (
  e: Array<string | FormItem>,
  toxicity: string,
  i: number
) => {
  let data = [...props.specificTargetOrganToxicitySingleExposures];
  let hazards = '';
  if (e.length) {
    hazards = `(${e
      .map((v) => (typeof v === 'string' ? v : v.value))
      .join('|')})`;
  }
  data[i].text = `${toxicity}${hazards}`;

  emits('update:specificTargetOrganToxicitySingleExposures', data);
};

const specificTargetOrganToxicityRepeatedExposuresValue = (
  value: string
): string => {
  return value.split('(')[0];
};

const specificTargetOrganToxicityRepeatedExposuresHazardsValue = (
  value: string
): Array<string> => {
  const pattern = /\(.*\)/g;
  const result = value.match(pattern);
  if (!result) return [];

  // (xxxx|xxxx|xxxx)の最初と最後の()を削除して、|で分割
  const hazards = result[0].slice(1).slice(0, -1).split('|');
  if (!hazards.length || hazards[0] == '') return [];

  return hazards;
};

const updateSpecificTargetOrganToxicityRepeatedExposures = (
  e: string | FormItem,
  hazardList: Array<string>,
  i: number
) => {
  const data = [...props.specificTargetOrganToxicityRepeatedExposures];
  let hazards = hazardList.length ? `(${hazardList.join('|')})` : '';

  if (typeof e === 'string') {
    data[i].text = `${e}${hazards}`;
  } else {
    data[i].text = `${e.value}${hazards}`;
  }

  emits('update:specificTargetOrganToxicityRepeatedExposures', data);
};

const deleteSpecificTargetOrganToxicityRepeatedExposures = (i: number) => {
  let data = [...props.specificTargetOrganToxicityRepeatedExposures];

  data.splice(i, 1);

  emits('update:specificTargetOrganToxicityRepeatedExposures', data);
};

const updateSpecificTargetOrganToxicityRepeatedExposuresHazards = (
  e: Array<string | FormItem>,
  toxicity: string,
  i: number
) => {
  let data = [...props.specificTargetOrganToxicityRepeatedExposures];
  let hazards = '';
  if (e.length) {
    hazards = `(${e
      .map((v) => (typeof v === 'string' ? v : v.value))
      .join('|')})`;
  }
  data[i].text = `${toxicity}${hazards}`;

  emits('update:specificTargetOrganToxicityRepeatedExposures', data);
};

const addReproductiveToxicities = (): void => {
  let data = [...props.reproductiveToxicities];
  data.push({
    id: 0,
    sds_id: '',
    text: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });

  emits('update:reproductiveToxicities', data);
};
const addSpecificTargetOrganToxicitySingleExposures = (): void => {
  let data = [...props.specificTargetOrganToxicitySingleExposures];
  data.push({
    id: 0,
    sds_id: '',
    text: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });

  emits('update:specificTargetOrganToxicitySingleExposures', data);
};
const addSpecificTargetOrganToxicityRepeatedExposureHazard = (): void => {
  let data = [...props.specificTargetOrganToxicityRepeatedExposures];
  data.push({
    id: 0,
    sds_id: '',
    text: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });

  emits('update:specificTargetOrganToxicityRepeatedExposures', data);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});

onUpdated((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
