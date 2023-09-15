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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
            <v-row
              v-for="(toxicity, i) in reproductiveToxicities"
              style="position: relative"
            >
              <v-col
                cols="1"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-overlay absolute :value="!!toxicity.deleted_at" opacity="0.2"
                  >削除するアイテム</v-overlay
                >
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="
                    openDeleteSection2ReproductiveToxicityModal(),
                      (selectedReproductiveToxicityIndex = i)
                  "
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
                  :rules="[hasNoNullText, required]"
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
                  :rules="[hasNoNullTextArray, requiredSelection]"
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
              style="position: relative"
            >
              <v-overlay absolute :value="!!exposure.deleted_at" opacity="0.2"
                >削除するアイテム</v-overlay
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
                  @click="
                    openDeleteSection2SingleExposureModal(),
                      (selectedSingleExposureIndex = i)
                  "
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
                  :rules="[hasNoNullText, required]"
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
                  :rules="[hasNoNullTextArray, requiredSelection]"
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
              style="position: relative"
            >
              <v-overlay absolute :value="!!exposure.deleted_at" opacity="0.2"
                >削除するアイテム</v-overlay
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
                  @click="
                    openDeleteSection2RepeatedExposureModal(),
                      (selectedRepeatedExposureIndex = i)
                  "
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
                  :rules="[hasNoNullText, required]"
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
                  :rules="[hasNoNullTextArray, requiredSelection]"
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
                  v-if="isEditing"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
    <v-dialog
      v-if="isEditing && deleteSection2ReproductiveToxicityModal"
      v-model="deleteSection2ReproductiveToxicityModal"
      width="500"
    >
      <template v-slot:activator="dialogActivator">
        <v-btn
          fab
          color="error"
          x-small
          v-on="dialogActivator.on"
          v-bind="dialogActivator.attr"
          @click="openDeleteSection2ReproductiveToxicityModal()"
        >
          <v-icon> mdi-minus </v-icon>
        </v-btn>
      </template>

      <v-card>
        <v-card-title class="text-h5 lighten-2">
          生殖毒性を削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
          <p>削除するデータ</p>
          データ:
          {{ reproductiveToxicities[selectedReproductiveToxicityIndex].text
          }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteReproductiveToxicities(selectedReproductiveToxicityIndex),
                closeDeleteSection2ReproductiveToxicityModal()
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="gray"
            text
            @click="closeDeleteSection2ReproductiveToxicityModal()"
          >
            キャンセル
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && deleteSection2SingleExposureModal"
      v-model="deleteSection2SingleExposureModal"
      width="500"
    >
      <template v-slot:activator="dialogActivator">
        <v-btn
          fab
          color="error"
          x-small
          v-on="dialogActivator.on"
          v-bind="dialogActivator.attr"
          @click="openDeleteSection2SingleExposureModal()"
        >
          <v-icon> mdi-minus </v-icon>
        </v-btn>
      </template>

      <v-card>
        <v-card-title class="text-h5 lighten-2">
          特定標的臓器・全身毒性（単回ばく露）を削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
          <p>削除するデータ</p>
          データ:
          {{
            specificTargetOrganToxicitySingleExposures[
              selectedSingleExposureIndex
            ].text
          }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteSpecificTargetOrganToxicitySingleExposures(
                selectedSingleExposureIndex
              ),
                closeDeleteSection2SingleExposureModal()
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="gray"
            text
            @click="closeDeleteSection2SingleExposureModal()"
          >
            キャンセル
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && deleteSection2RepeatedExposureModal"
      v-model="deleteSection2RepeatedExposureModal"
      width="500"
    >
      <template v-slot:activator="dialogActivator">
        <v-btn
          fab
          color="error"
          x-small
          v-on="dialogActivator.on"
          v-bind="dialogActivator.attr"
          @click="openDeleteSection2RepeatedExposureModal()"
        >
          <v-icon> mdi-minus </v-icon>
        </v-btn>
      </template>

      <v-card>
        <v-card-title class="text-h5 lighten-2">
          特定標的臓器・全身毒性（反復ばく露）を削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
          <p>削除するデータ</p>
          データ:
          {{
            specificTargetOrganToxicityRepeatedExposures[
              selectedRepeatedExposureIndex
            ].text
          }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteSpecificTargetOrganToxicityRepeatedExposures(
                selectedRepeatedExposureIndex
              ),
                closeDeleteSection2RepeatedExposureModal()
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="gray"
            text
            @click="closeDeleteSection2RepeatedExposureModal()"
          >
            キャンセル
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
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
import { required, requiredSelection, hasNoNullTextArray, hasNoNullText } from '@/lib/rule';

export interface SdsSection2Ghs {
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
}

export interface ReproductiveToxicity {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface ToxicitySingleExposure {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface ToxicityRepeatedExposure {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  sdsSection2Ghs: {
    type: Object as PropType<SdsSection2Ghs>,
    required: true,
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
  isEditing: {
    type: Boolean,
    default: false,
  },
});
const isValid = ref<boolean>(false);
const hint = '|(半角バーティカルバー)区切りでCSV出力時に複数の値を保持できます';

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:sdsSection2Ghs', data: SdsSection2Ghs): void;
  (e: 'update:reproductiveToxicities', data: Array<ReproductiveToxicity>): void;
  (
    e: 'update:specificTargetOrganToxicitySingleExposures',
    data: Array<ToxicitySingleExposure>
  ): void;
  (
    e: 'update:specificTargetOrganToxicityRepeatedExposures',
    data: Array<ToxicityRepeatedExposure>
  ): void;
}>();

const form = ref<any | null>(null);
const selectedReproductiveToxicityIndex = ref<number>(0);
const selectedSingleExposureIndex = ref<number>(0);
const selectedRepeatedExposureIndex = ref<number>(0);

const deleteSection2ReproductiveToxicityModal = ref<boolean>(false);
const deleteSection2SingleExposureModal = ref<boolean>(false);
const deleteSection2RepeatedExposureModal = ref<boolean>(false);
const openDeleteSection2ReproductiveToxicityModal = (): void => {
  deleteSection2ReproductiveToxicityModal.value = true;
};
const openDeleteSection2SingleExposureModal = (): void => {
  deleteSection2SingleExposureModal.value = true;
};
const openDeleteSection2RepeatedExposureModal = (): void => {
  deleteSection2RepeatedExposureModal.value = true;
};
const closeDeleteSection2ReproductiveToxicityModal = (): void => {
  deleteSection2ReproductiveToxicityModal.value = false;
};
const closeDeleteSection2SingleExposureModal = (): void => {
  deleteSection2SingleExposureModal.value = false;
};
const closeDeleteSection2RepeatedExposureModal = (): void => {
  deleteSection2RepeatedExposureModal.value = false;
};
const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const explosivesValue = computed(() => {
  let list = props.sdsSection2Ghs.explosives.split('|');

  return list.filter((x) => x !== '');
});

const updateExplosives = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.explosives = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const flammableGasesValue = computed(() => {
  let list = props.sdsSection2Ghs.flammable_gases.split('|');

  return list.filter((x) => x !== '');
});

const updateFlammableGases = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.flammable_gases = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const aerosolsValue = computed(() => {
  let list = props.sdsSection2Ghs.aerosols.split('|');

  return list.filter((x) => x !== '');
});

const updateAerosols = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.aerosols = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const oxidizingGasesValue = computed(() => {
  let list = props.sdsSection2Ghs.oxidizing_gases.split('|');

  return list.filter((x) => x !== '');
});

const updateOxidizingGases = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.oxidizing_gases = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const gasesUnderPressureValue = computed(() => {
  let list = props.sdsSection2Ghs.gases_under_pressure.split('|');

  return list.filter((x) => x !== '');
});

const updateGasesUnderPressure = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.gases_under_pressure = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const flammableLiquidsValue = computed(() => {
  let list = props.sdsSection2Ghs.flammable_liquids.split('|');

  return list.filter((x) => x !== '');
});

const updateFlammableLiquids = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.flammable_liquids = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const flammableSolidsValue = computed(() => {
  let list = props.sdsSection2Ghs.flammable_solids.split('|');

  return list.filter((x) => x !== '');
});

const updateFlammableSolids = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.flammable_solids = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const selfReactiveValue = computed(() => {
  let list = props.sdsSection2Ghs.self_reactive.split('|');

  return list.filter((x) => x !== '');
});

const updateSelfReactive = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.self_reactive = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const pyrophoricLiquidsValue = computed(() => {
  let list = props.sdsSection2Ghs.pyrophoric_liquids.split('|');

  return list.filter((x) => x !== '');
});

const updatePyrophoricLiquids = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.pyrophoric_liquids = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const pyrophoricSolidsValue = computed(() => {
  let list = props.sdsSection2Ghs.pyrophoric_solids.split('|');

  return list.filter((x) => x !== '');
});

const updatePyrophoricSolids = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.pyrophoric_solids = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const selfHeatingValue = computed(() => {
  let list = props.sdsSection2Ghs.self_heating.split('|');

  return list.filter((x) => x !== '');
});

const updateSelfHeating = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.self_heating = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const substancesAndMixturesValue = computed(() => {
  let list = props.sdsSection2Ghs.substances_and_mixtures.split('|');

  return list.filter((x) => x !== '');
});

const updateSubstancesAndMixtures = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.substances_and_mixtures = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const oxidizingLiquidsValue = computed(() => {
  let list = props.sdsSection2Ghs.oxidizing_liquids.split('|');

  return list.filter((x) => x !== '');
});

const updateOxidizingLiquids = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.oxidizing_liquids = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const oxidizingSolidsValue = computed(() => {
  let list = props.sdsSection2Ghs.oxidizing_solids.split('|');

  return list.filter((x) => x !== '');
});

const updateOxidizingSolids = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.oxidizing_solids = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const organicPeroxidesValue = computed(() => {
  let list = props.sdsSection2Ghs.organic_peroxides.split('|');

  return list.filter((x) => x !== '');
});

const updateOrganicPeroxides = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.organic_peroxides = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const corrosiveToMetalsValue = computed(() => {
  let list = props.sdsSection2Ghs.corrosive_to_metals.split('|');

  return list.filter((x) => x !== '');
});

const updateCorrosiveToMetals = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.corrosive_to_metals = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const desensitizedExplosivesValue = computed(() => {
  let list = props.sdsSection2Ghs.desensitized_explosives.split('|');

  return list.filter((x) => x !== '');
});

const updateDesensitizedExplosives = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.desensitized_explosives = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const acuteToxicityOralValue = computed(() => {
  let list = props.sdsSection2Ghs.acute_toxicity_oral.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityOral = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.acute_toxicity_oral = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const acuteToxicityDermalValue = computed(() => {
  let list = props.sdsSection2Ghs.acute_toxicity_dermal.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityDermal = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.acute_toxicity_dermal = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const acuteToxicityInhalationGasesValue = computed(() => {
  let list = props.sdsSection2Ghs.acute_toxicity_inhalation_gases.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityInhalationGases = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.acute_toxicity_inhalation_gases = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const acuteToxicityInhalationVapoursValue = computed(() => {
  let list = props.sdsSection2Ghs.acute_toxicity_inhalation_vapours.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityInhalationVapours = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.acute_toxicity_inhalation_vapours = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const acuteToxicityInhalationDustsValue = computed(() => {
  let list = props.sdsSection2Ghs.acute_toxicity_inhalation_dusts.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityInhalationDusts = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.acute_toxicity_inhalation_dusts = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const acuteToxicityInhalationMistsValue = computed(() => {
  let list = props.sdsSection2Ghs.acute_toxicity_inhalation_mists.split('|');

  return list.filter((x) => x !== '');
});

const updateAcuteToxicityInhalationMists = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.acute_toxicity_inhalation_mists = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const skinCorrosionIrritationValue = computed(() => {
  let list = props.sdsSection2Ghs.skin_corrosion_irritation.split('|');

  return list.filter((x) => x !== '');
});

const updateSkinCorrosionIrritation = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.skin_corrosion_irritation = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const seriousEyeDamageIrritationValue = computed(() => {
  let list = props.sdsSection2Ghs.serious_eye_damage_irritation.split('|');

  return list.filter((x) => x !== '');
});

const updateSeriousEyeDamageIrritation = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.serious_eye_damage_irritation = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const respiratorySensitizationValue = computed(() => {
  let list = props.sdsSection2Ghs.respiratory_sensitization.split('|');

  return list.filter((x) => x !== '');
});

const updateRespiratorySensitization = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.respiratory_sensitization = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const skinSensitizationValue = computed(() => {
  let list = props.sdsSection2Ghs.skin_sensitization.split('|');

  return list.filter((x) => x !== '');
});

const updateSkinSensitization = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.skin_sensitization = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const germCellMutagenicityValue = computed(() => {
  let list = props.sdsSection2Ghs.germ_cell_mutagenicity.split('|');

  return list.filter((x) => x !== '');
});

const updateGermCellMutagenicity = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.germ_cell_mutagenicity = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const carcinogenicityValue = computed(() => {
  let list = props.sdsSection2Ghs.carcinogenicity.split('|');

  return list.filter((x) => x !== '');
});

const updateCarcinogenicity = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.carcinogenicity = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const aspirationHazardValue = computed(() => {
  let list = props.sdsSection2Ghs.aspiration_hazard.split('|');

  return list.filter((x) => x !== '');
});

const updateAspirationHazard = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.aspiration_hazard = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const hazardousToTheAquaticEnvironmentAcuteValue = computed(() => {
  let list =
    props.sdsSection2Ghs.hazardous_to_the_aquatic_environment_acute.split('|');

  return list.filter((x) => x !== '');
});

const updateHazardousToTheAquaticEnvironmentAcute = (
  e: Array<string | FormItem>
) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.hazardous_to_the_aquatic_environment_acute = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const hazardousToTheAquaticEnvironmentLongTermValue = computed(() => {
  let list =
    props.sdsSection2Ghs.hazardous_to_the_aquatic_environment_long_term.split('|');

  return list.filter((x) => x !== '');
});

const updateHazardousToTheAquaticEnvironmentLongTerm = (
  e: Array<string | FormItem>
) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.hazardous_to_the_aquatic_environment_long_term = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
};

const hazardousToTheOzoneLayerValue = computed(() => {
  let list = props.sdsSection2Ghs.hazardous_to_the_ozone_layer.split('|');

  return list.filter((x) => x !== '');
});

const updateHazardousToTheOzoneLayer = (e: Array<string | FormItem>) => {
  const updatedData = { ...props.sdsSection2Ghs };
  updatedData.hazardous_to_the_ozone_layer = String(
    e.map((v) => (typeof v === 'string' ? v : v.value)).join('|')
  );

  emits('update:sdsSection2Ghs', updatedData);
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
  data[i].deleted_at = DateTime.local().toString();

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
  data[i].deleted_at = DateTime.local().toString();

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
  data[i].deleted_at = DateTime.local().toString();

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
    sds_id: props.sdsSection2Ghs.sds_id,
    sds_product_id: props.sdsSection2Ghs.sds_product_id,
    text: '-',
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
    sds_id: props.sdsSection2Ghs.sds_id,
    sds_product_id: props.sdsSection2Ghs.sds_product_id,
    text: '-',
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
    sds_id: props.sdsSection2Ghs.sds_id,
    sds_product_id: props.sdsSection2Ghs.sds_product_id,
    text: '-',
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
