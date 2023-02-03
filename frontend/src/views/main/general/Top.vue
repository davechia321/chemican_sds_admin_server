<template>
  <div>
    <!-- ヒーローエリア  -->
    <v-container
      fluid
      fill-height
      style="background-color: white; height: 100%"
      class="py-10"
      id="top_hero"
    >
      <v-flex>
        <v-row class="d-flex justify-center">
          <v-col cols="10" sm="10" md="5" v-if="!$vuetify.breakpoint.mdAndUp">
            <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
          </v-col>
          <v-col cols="10" sm="10" md="5">
            <div
              class="text-center font-weight-bold mb-5"
              :class="$vuetify.breakpoint.mdAndUp ? 'text-h1' : 'text-h2'"
            >
              ケミカン<br v-if="$vuetify.breakpoint.mdAndUp" />SDS-OCR
            </div>
            <div class="text-h6 text-left font-weight-bold mb-5">
              SDSをスキャンするだけで
            </div>
            <div class="text-h6 text-left font-weight-bold mb-5">
              大切なデータを自動で管理！
            </div>
            <v-divider />
            <div class="text-body1 text-left my-2">
              <v-icon large color="primary">mdi-information</v-icon>
              もうSDSからデータを転記する必要なし！
            </div>
            <div class="text-body1 text-left my-2">
              <v-icon large color="primary">mdi-information</v-icon>
              あちこちに散財するSDSを一元で管理できる！
            </div>
            <div class="text-body1 text-left my-2">
              <v-icon large color="primary">mdi-information</v-icon>
              改正された労働安全衛生法を遵守できる！
            </div>
            <BaseButtonSubmit
              class="mt-2"
              text="無料で使ってみる"
              @click="$router.push({ name: 'signUp' })"
              width="40%"
            />
          </v-col>
          <v-col cols="10" sm="10" md="5" v-if="$vuetify.breakpoint.mdAndUp">
            <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
          </v-col>
        </v-row>
      </v-flex>
    </v-container>

    <!-- AI-OCRがSDSをデータ化します  -->
    <v-container
      fluid
      style="background-color: #f0f0f0; height: 100%"
      id="top_description"
    >
      <v-flex>
        <v-row class="d-flex justify-center">
          <v-col cols="10" align="center">
            <div class="text-h4 text-center font-weight-bold my-5">
              AI-OCRがSDSをデータ化します
            </div>
            <v-sheet color="black" height="2" width="30%" class="my-5" />
            <v-img src="/img/mock.png" aspect-ratio="1.4" contain width="80%" />
            <div class="text-body1 text-center my-2">
              AIなので、読み取り範囲や精度、対応言語は今後も向上し続けます。<br />
              無料でケミカンSDS-OCRをお試しください。
            </div>
            <v-btn
              color="primary lighten-1"
              @click="$router.push({ name: 'signUp' })"
              width="30%"
              class="my-5"
            >
              <div class="text-body1 text-center font-weight-bold white--text">
                無料で使ってみる
              </div>
            </v-btn>
          </v-col>
        </v-row>
      </v-flex>
    </v-container>

    <!-- 3つの特徴  -->
    <v-container
      fluid
      style="background-color: #ffffff; height: 100%"
      class="d-flex flex-column align-center py-10"
      id="top_feature"
    >
      <div class="text-h4 text-center font-weight-bold mt-5">
        「ケミカンSDS-OCR」の<br v-if="!$vuetify.breakpoint.mdAndUp" />3つの特徴
      </div>
      <v-sheet color="black" height="2" width="30%" class="my-5" />
      <v-flex class="my-5">
        <v-row class="d-flex justify-center">
          <v-col cols="9" sm="4" md="4" lg="4" xl="4" align="center">
            <v-img src="/img/lp/feature_data.svg" contain width="70%" />
            <div v-if="!$vuetify.breakpoint.smAndUp">
              <div class="text-body1 text-center font-weight-bold my-2">
                AI-OCRがSDSをデータ化
              </div>
              <div class="text-body1 text-center my-2">
                様々な形式のSDSをスキャンし、データ化。<br />多数のSDSも読み取れます。<br />読み取り精度、範囲は今後も向上していきます。
              </div>
            </div>
          </v-col>

          <v-col cols="9" sm="4" md="4" lg="4" xl="4" align="center">
            <v-img src="/img/lp/feature_user.svg" contain width="70%" />
            <div v-if="!$vuetify.breakpoint.smAndUp">
              <div class="text-body1 text-center font-weight-bold my-2">
                ユーザー数制限なし！SDSを一元管理！
              </div>
              <div class="text-body1 text-center my-2">
                ユーザー数に制限はありません。<br />登録したSDSは、社内ユーザーなら<br />いつでも誰でも確認できます。
              </div>
            </div>
          </v-col>

          <v-col cols="9" sm="4" md="4" lg="4" xl="4" align="center">
            <v-img src="/img/lp/feature_management.svg" contain width="70%" />
            <div v-if="!$vuetify.breakpoint.smAndUp">
              <div class="text-body1 text-center font-weight-bold my-2">
                SDSの有効期限も管理ができる
              </div>
              <div class="text-body1 text-center my-2">
                発行されてから5年以上経過したSDSを自動でアラート。<br />最新のSDSを管理するために役立ちます。
              </div>
            </div>
          </v-col>
        </v-row>

        <v-row class="d-flex justify-center" v-if="$vuetify.breakpoint.smAndUp">
          <v-col cols="9" sm="4" md="4" lg="4" xl="4" align="center">
            <div class="text-body1 text-center font-weight-bold my-2">
              AI-OCRがSDSをデータ化
            </div>
            <div class="text-body1 text-center my-2">
              様々な形式のSDSをスキャンし、データ化。<br />多数のSDSも読み取れます。<br />読み取り精度、範囲は今後も向上していきます。
            </div>
          </v-col>

          <v-col cols="9" sm="4" md="4" lg="4" xl="4" align="center">
            <div class="text-body1 text-center font-weight-bold my-2">
              ユーザー数制限なし！SDSを一元管理！
            </div>
            <div class="text-body1 text-center my-2">
              ユーザー数に制限はありません。<br />登録したSDSは、社内ユーザーなら<br />いつでも誰でも確認できます。
            </div>
          </v-col>

          <v-col cols="9" sm="4" md="4" lg="4" xl="4" align="center">
            <div class="text-body1 text-center font-weight-bold my-2">
              SDSの有効期限も管理ができる
            </div>
            <div class="text-body1 text-center my-2">
              発行されてから5年以上経過したSDSを自動でアラート。<br />最新のSDSを管理するために役立ちます。
            </div>
          </v-col>
        </v-row>
      </v-flex>
    </v-container>

    <!-- 法令遵守  -->
    <v-container
      fluid
      style="background-color: #047857; height: 100%"
      class="d-flex flex-column align-center py-10"
      id="top_compliance"
    >
      <v-flex>
        <v-row class="d-flex justify-center">
          <v-col cols="8" xs="10" align="center">
            <div class="text-h4 text-center font-weight-bold mt-5 white--text">
              改正された労働安全衛生法も遵守できます
            </div>
            <v-sheet color="white" height="2" width="30%" class="my-5" />
            <div class="text-body1 text-center mt-5 white--text">
              2023年（令和5年）4月より、SDSは、5年に1回、記載内容に変更がないかを確認する義務が課されます。
              この確認は、施行日（2023年4月1日）よりも前に作成されたSDSも対象です。
              ケミカンSDS-OCRであれば、SDSの期限も簡単に管理できます。
            </div>
            <v-btn
              depressed
              color="white"
              width="80%"
              class="my-10"
              @click="$router.push({ name: 'signUp' })"
            >
              <div
                class="text-body1 text-center font-weight-bold primary--text"
              >
                無料で使ってみる
              </div>
            </v-btn>
          </v-col>
        </v-row>
      </v-flex>
    </v-container>

    <!-- 料金プラン  -->
    <v-container
      fluid
      style="background-color: #f0f0f0; height: 100%"
      class="d-flex flex-column align-center py-10 px-10"
      id="top_price"
    >
      <v-flex>
        <v-row class="d-flex justify-center">
          <v-col cols="12" align="center">
            <div class="text-h4 text-center font-weight-bold mt-5">
              「ケミカンSDS-OCR」の料金体系​
            </div>
            <v-sheet color="black" height="2" width="30%" class="my-5" />
            <div class="text-h6 text-center font-weight-bold mt-5">
              ご契約は年間契約、お支払いは毎月分割となります。<br />
              登録するSDSの件数で料金が変わります。
            </div>
            <v-row class="d-flex justify-center my-5">
              <!-- フリープラン -->
              <v-col cols="10" sm="6" md="3" align="center">
                <v-card height="100%" outlined>
                  <v-card-text>
                    <div class="text-h6 text-left font-weight-bold">
                      フリープラン
                    </div>
                    <div class="text-body2 text-left text--disabled">
                      まずは試してみたい方へ
                    </div>
                    <br />
                    <div class="text-left text--primary">
                      <span class="text-h4 text-left font-weight-bold"
                        >無料</span
                      >/月
                    </div>
                    <br />
                    <v-btn
                      outlined
                      color="primary"
                      @click="$router.push({ name: 'signUp' })"
                    >
                      <div
                        class="text-body1 text-center font-weight-bold primary--text"
                      >
                        まずは無料で試してみる
                      </div>
                    </v-btn>
                    <v-flex class="my-5">
                      <v-row class="d-flex justify-center" no-gutters>
                        <v-col
                          cols="2"
                          justify="start"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left text--primary">
                            SDSアップロード上限件数<br />
                            計<span class="text-h4">10</span>件
                          </div>
                        </v-col>
                      </v-row>
                      <v-row class="d-flex justify-center">
                        <v-col
                          cols="2"
                          align="center"
                          justify="center"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left text--primary">
                            ご利用可能ユーザー数<br />
                            <span class="text-h4">上限なし</span>
                          </div>
                        </v-col>
                      </v-row>
                      <v-row class="d-flex justify-center">
                        <v-col
                          cols="2"
                          align="center"
                          justify="center"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left text--primary">
                            SDSの期限管理<br />
                            <span class="text-h4">あり</span>
                          </div>
                        </v-col>
                      </v-row>
                    </v-flex>
                    <div class="text-body1 text-left text--primary">
                      *
                      会員登録直後は一律フリープランとなっており、お客様ご自身で有料プランへ変更されない限りは請求が発生することはありません。
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>

              <!-- スタータープラン -->
              <!-- <v-col cols="10" sm="6" md="3" align="center">
                <v-card height="100%" outlined>
                  <v-card-text>
                    <div
                      class="text-h6 text-left font-weight-bold primary--text"
                    >
                      スタータープラン
                    </div>
                    <div class="text-body2 text-left primary--text">
                      中小規模の組織やチームのプラン
                    </div>
                    <br />
                    <div class="text-left primary--text">
                      <span class="text-h4 text-left font-weight-medium"
                        >15,000円</span
                      >/月
                    </div>
                    <br />
                    <v-btn
                      color="primary"
                      @click="$router.push({ name: 'signUp' })"
                    >
                      <div
                        class="text-body1 text-center font-weight-bold white--text"
                      >
                        まずは無料で試してみる
                      </div>
                    </v-btn>
                    <v-flex class="my-5">
                      <v-row class="d-flex justify-center" no-gutters>
                        <v-col
                          cols="2"
                          justify="start"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left primary--text">
                            SDSアップロード上限件数<br />
                            計<span class="text-h4">1,000</span>件
                          </div>
                        </v-col>
                      </v-row>
                      <v-row class="d-flex justify-center">
                        <v-col
                          cols="2"
                          align="center"
                          justify="center"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left primary--text">
                            ご利用可能ユーザー数<br />
                            <span class="text-h4">上限なし</span>
                          </div>
                        </v-col>
                      </v-row>
                      <v-row class="d-flex justify-center">
                        <v-col
                          cols="2"
                          align="center"
                          justify="center"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left primary--text">
                            SDSの期限管理<br />
                            <span class="text-h4">あり</span>
                          </div>
                        </v-col>
                      </v-row>
                    </v-flex>
                    <div class="text-body1 text-left primary--text">
                      * 料金は税別です<br />
                      *
                      SDSは5年に1回、記載内容に変更がないかを確認する義務があります
                    </div>
                  </v-card-text>
                </v-card>
              </v-col> -->

              <!-- ビジネスプラン -->
              <v-col cols="10" sm="6" md="3" align="center">
                <v-card height="100%" color="primary" outlined>
                  <v-card-text>
                    <div class="text-h6 text-left font-weight-bold white--text">
                      ビジネスプラン
                    </div>
                    <div class="text-body2 text-left white--text">
                      本格的にSDS管理を行うプラン
                    </div>
                    <br />
                    <div class="text-left white--text">
                      <span class="text-h4 text-left font-weight-medium"
                        >40,000円</span
                      >/月
                    </div>
                    <br />
                    <v-btn
                      color="white"
                      @click="$router.push({ name: 'signUp' })"
                    >
                      <div
                        class="text-body1 text-center font-weight-bold primary--text"
                      >
                        まずは無料で試してみる
                      </div>
                    </v-btn>
                    <v-flex class="my-5">
                      <v-row class="d-flex justify-center" no-gutters>
                        <v-col
                          cols="2"
                          justify="start"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left white--text">
                            SDSアップロード上限件数<br />
                            計<span class="text-h4">4,000</span>件
                          </div>
                        </v-col>
                      </v-row>
                      <v-row class="d-flex justify-center">
                        <v-col
                          cols="2"
                          align="center"
                          justify="center"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left white--text">
                            ご利用可能ユーザー数<br />
                            <span class="text-h4">上限なし</span>
                          </div>
                        </v-col>
                      </v-row>
                      <v-row class="d-flex justify-center">
                        <v-col
                          cols="2"
                          align="center"
                          justify="center"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left white--text">
                            SDSの期限管理<br />
                            <span class="text-h4">あり</span>
                          </div>
                        </v-col>
                      </v-row>
                    </v-flex>
                    <div class="text-body1 text-left white--text">
                      * 料金は税別です<br />
                      *
                      SDSは5年に1回、記載内容に変更がないかを確認する義務があります
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>

              <!-- エンタープライズプラン -->
              <v-col cols="10" sm="6" md="3" align="center">
                <v-card height="100%" outlined>
                  <v-card-text>
                    <div
                      class="text-h6 text-left font-weight-bold primary--text"
                    >
                      エンタープライズプラン
                    </div>
                    <div class="text-body2 text-left primary--text">
                      アップロード件数上限なしのプラン
                    </div>
                    <br />
                    <div class="text-left primary--text">
                      <span class="text-h4 text-left font-weight-medium"
                        >100,000円</span
                      >/月
                    </div>
                    <br />
                    <v-btn
                      color="primary"
                      @click="$router.push({ name: 'signUp' })"
                    >
                      <div
                        class="text-body1 text-center font-weight-bold white--text"
                      >
                        まずは無料で試してみる
                      </div>
                    </v-btn>
                    <v-flex class="my-5">
                      <v-row class="d-flex justify-center" no-gutters>
                        <v-col
                          cols="2"
                          justify="start"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left primary--text">
                            SDSアップロード上限件数<br />
                            <span class="text-h4">上限なし</span>
                          </div>
                        </v-col>
                      </v-row>
                      <v-row class="d-flex justify-center">
                        <v-col
                          cols="2"
                          align="center"
                          justify="center"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left primary--text">
                            ご利用可能ユーザー数<br />
                            <span class="text-h4">上限なし</span>
                          </div>
                        </v-col>
                      </v-row>
                      <v-row class="d-flex justify-center">
                        <v-col
                          cols="2"
                          align="center"
                          justify="center"
                          class="d-flex align-center"
                        >
                          <v-icon large color="primary lighten-3"
                            >mdi-check-circle</v-icon
                          >
                        </v-col>
                        <v-col cols="10" align="left">
                          <div class="text-body1 text-left primary--text">
                            SDSの期限管理<br />
                            <span class="text-h4">あり</span>
                          </div>
                        </v-col>
                      </v-row>
                    </v-flex>
                    <div class="text-body1 text-left primary--text">
                      * 料金は税別です<br />
                      *
                      SDSは5年に1回、記載内容に変更がないかを確認する義務があります
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </v-col>
        </v-row>
      </v-flex>
    </v-container>

    <!-- 見積ボタン  -->
    <v-container
      fluid
      style="background-color: #f0f0f0; height: 100%"
      class="d-flex flex-column align-center py-10 px-10"
      id="top_quote"
    >
      <v-flex>
        <v-row class="d-flex justify-center">
          <v-col cols="6" align="center">
            <v-btn
              color="black"
              depressed
              outlined
              style="background-color: white"
              @click="$router.push({ name: 'inquiry' })"
            >
              <div
                class="text-body1 text-center font-weight-medium black--text"
              >
                資料をダウンロード
              </div>
            </v-btn>
          </v-col>

          <v-col cols="6" align="center">
            <v-btn
              color="black"
              depressed
              outlined
              style="background-color: white"
              :to="{ name: 'quotation' }"
            >
              <div
                class="text-body1 text-center font-weight-medium black--text"
              >
                見積書をダウンロード
              </div>
            </v-btn>
          </v-col>
        </v-row>
      </v-flex>
    </v-container>

    <!-- ご利用はかんたん２ステップ  -->
    <v-container
      fluid
      fill-height
      style="background-color: white"
      class="pb-10"
      id="top_step"
    >
      <v-flex>
        <v-row class="d-flex justify-center">
          <v-col cols="12" align="center">
            <div class="text-h4 text-center font-weight-bold mt-5">
              ご利用はかんたん２ステップ
            </div>
            <v-sheet color="black" height="2" width="10%" class="my-5" />
          </v-col>
        </v-row>
        <v-row
          class="d-flex justify-center align-center"
          dense
          v-bind:class="{
            'flex-column': $vuetify.breakpoint.mdAndUp === false,
          }"
        >
          <v-col cols="10" md="4" align="center">
            <v-card
              flat
              style="background-color: #f0f0f0"
              height="100%"
              class="pb-10 pt-4"
            >
              <v-card-text>
                <div class="text-h6 text-center font-weight-bold text--primary">
                  STEP 1
                </div>
                <div
                  class="text-h5 text-center font-weight-bold primary--text mb-6"
                >
                  利用登録
                </div>
                <div
                  class="text-h6 text-center font-weight-regular text--primary"
                >
                  「無料で使ってみる」ボタンから登録してください。
                </div>
                <v-btn
                  color="primary lighten-2"
                  @click="$router.push({ name: 'signUp' })"
                  width="90%"
                  class="mt-5"
                >
                  <div
                    class="text-body1 text-center font-weight-bold white--text"
                  >
                    無料で使ってみる
                  </div>
                </v-btn>
              </v-card-text>
            </v-card>
          </v-col>
          <v-col
            cols="10"
            md="1"
            align="center"
            class="d-flex justify-center"
            height="100%"
          >
            <v-icon x-large color="primary" v-if="$vuetify.breakpoint.mdAndUp">
              mdi-chevron-right
            </v-icon>
            <v-icon x-large color="primary" v-else> mdi-chevron-down </v-icon>
          </v-col>
          <v-col cols="10" md="4" align="center">
            <v-card
              flat
              style="background-color: #f0f0f0"
              height="100%"
              class="pb-10 pt-4"
            >
              <v-card-text>
                <div class="text-h6 text-center font-weight-bold text--primary">
                  STEP 2
                </div>
                <div
                  class="text-h5 text-center font-weight-bold primary--text mb-6"
                >
                  SDSのアップロード
                </div>
                <div
                  class="text-h6 text-center font-weight-regular text--primary"
                >
                  スキャンしたいSDSをケミカンSDS-OCRにアップロードしてください。
                </div>
                <v-sheet height="40px" color="#f0f0f0" />
              </v-card-text>
            </v-card>
          </v-col>
        </v-row>
      </v-flex>
    </v-container>
  </div>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';

@Component({
  components: {
    BaseButtonSubmit,
  },
})
export default class Login extends Vue {
  public model = null;
}
</script>

<style></style>
