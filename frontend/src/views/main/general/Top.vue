<template>
  <main class="top">
    <section class="first-visual" id="s01">
      <div class="first-visual--wrap">
        <div class="first-visual--main">
          <h1>SDSから必要情報を<br />正確にデータ化</h1>
          <p class="read">
            ケミカンはSDSを正確にデータ化し、<br />企業の化学物質管理をサポートするクラウドサービスです。<br />安衛法や化管法など、法改正への対応にも最適です。
          </p>
          <ul class="first-visual--button">
            <li>
              <router-link to="/signup" class="button"
                >無料で試してみる</router-link
              >
            </li>
            <li>
              <router-link to="/inquiry" class="button button_line"
                >資料ダウンロード</router-link
              >
            </li>
          </ul>
        </div>
        <div class="first-visual--picture">
          <div class="first-visual--picture--wrap">
            <a
              href="/files/sample.xlsx"
              target="_blank"
              class="first-visual--picture--pop first-visual--picture--pop_1"
            >
              <img
                src="/img/top/icon_download.min.png"
                alt=""
                width="57"
                height="57"
              />
              <div>
                <h2>Excelでダウンロード可能</h2>
                <p>サンプルファイルを見る</p>
              </div>
            </a>

            <router-link
              :to="{ name: 'top', hash: '#s03' }"
              class="first-visual--picture--pop first-visual--picture--pop_2"
            >
              <img
                src="/img/top/icon_data.min.png"
                alt=""
                width="57"
                height="57"
              />
              <div>
                <h2>主要7章分の項目をデータ化</h2>
                <p>対象項目一覧</p>
              </div>
            </router-link>
          </div>
        </div>
      </div>
      <div class="bg-circle first-visual--bg1"></div>
      <div class="bg-circle first-visual--bg2"></div>
      <div class="bg-circle first-visual--bg3"></div>
      <div class="bg-circle first-visual--bg4"></div>
      <div class="bg-circle first-visual--bg5"></div>
      <div class="bg-circle first-visual--bg6"></div>
      <div class="bg-circle first-visual--bg7"></div>
      <div class="bg-circle first-visual--bg8"></div>
      <div class="bg-circle first-visual--bg9"></div>
    </section>

    <section class="beginning" id="s02">
      <div class="beginning--wrap">
        <h2>化学物質管理の第一歩は<br />SDS管理から</h2>
        <p>
          保管しているSDSは、すべて最新ですか？<br />法令改正の影響があるSDSをすぐ見つけられますか？<br />化学物質のリスクを自立的に管理するためには、<br />まずはSDSを正確なデータで管理する必要があります。
        </p>

        <div class="beginning--image">
          <img
            src="/img/top/beginning_01.min.png"
            alt=""
            width="513"
            height="513"
          />
        </div>

        <h2>ケミカンならSDSを<br />正確にデータ化できます</h2>
        <p>
          PDFをアップロードするだけで、必要情報を正確にデータ化。<br />AI-OCRと人力チェックによって精度99%を実現します。<br />データはExcelでダウンロードできるので様々な業務に活用できます。
        </p>
        <br />
        <p>
          <span class="font-weight-bold">導入いただいている企業様</span>
          <div class="testimonial-wrapper">
            <img src="/img/top/kao_logo.png" />
            <img src="/img/top/tok_logo.png" />
            <img src="/img/top/emtr_logo.png"  />
          </div>
        </p>
      </div>
      <div class="bg-circle beginning--bg1"></div>
      <div class="bg-circle beginning--bg2"></div>
      <div class="bg-circle beginning--bg3"></div>
      <div class="bg-circle beginning--bg4"></div>
    </section>

    <section class="digitization" id="s03">
      <div class="digitization--wrap">
        <h2>SDSの主要7章分のデータ化に対応</h2>
        <p class="read">
          言語は日本語と英語にのみ対応（対象範囲及び対象言語は随時拡大）
        </p>

        <div class="digitization--chapter">
          <h3>
            <span class="digitization--chapter--num">第1章</span>
            <span class="digitization--chapter--title">化学品及び会社情報</span>
          </h3>
          <p>化学品名称、SDS作成日、改訂日、SDS発行企業の情報</p>
        </div>
        <div class="digitization--chapter">
          <h3>
            <span class="digitization--chapter--num">第2章</span>
            <span class="digitization--chapter--title">危険有害性の要約</span>
          </h3>
          <p>GHS分類、GHSラベル等</p>
        </div>
        <div class="digitization--chapter">
          <h3>
            <span class="digitization--chapter--num">第3章</span>
            <span class="digitization--chapter--title">組成及び成分情報</span>
          </h3>
          <p>成分情報、CAS、含有量等</p>
        </div>
        <div class="digitization--chapter">
          <h3>
            <span class="digitization--chapter--num">第8章</span>
            <span class="digitization--chapter--title"
              >ばく露防止及び保護措置</span
            >
          </h3>
          <p>ばく露限界値等</p>
        </div>
        <div class="digitization--chapter">
          <h3>
            <span class="digitization--chapter--num">第9章</span>
            <span class="digitization--chapter--title"
              >物理的及び化学的性質</span
            >
          </h3>
          <p>物理的状態、形状、引火点等</p>
        </div>
        <div class="digitization--chapter">
          <h3>
            <span class="digitization--chapter--num">第14章</span>
            <span class="digitization--chapter--title">輸送上の注意</span>
          </h3>
          <p>国連番号</p>
        </div>
        <div class="digitization--chapter">
          <h3>
            <span class="digitization--chapter--num">第15章</span>
            <span class="digitization--chapter--title">適用法令</span>
          </h3>
          <p>安衛法、化管法、毒劇法、化審法はじめ、日本の主要法令すべて</p>
        </div>

        <div class="digitization--point">
          <div class="digitization--point--section">
            <img
              src="/img/top/icon_search.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>便利な条件検索</h3>
              <p>
                特定条件を満たすSDSを簡単にリスト化できます<br />今後もアップデートにより利便性が増す予定です
              </p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_download.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>一括ダウンロード（Excel）</h3>
              <p>
                基幹システムへのインポートも可能です<br /><a
                  href="/files/sample.xlsx"
                  target="_blank"
                  >サンプルファイルを見る</a
                >
              </p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_write.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>手動編集可能</h3>
              <p>
                データ化された内容を手動で編集出来ます<br />備考メモ欄も用意しています
              </p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_lock.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>セキュリティ対策</h3>
              <p>
                IP制限はもちろん、閲覧権限の管理も可能です<br />情報の取り扱い上、ISO27001（ISMS認証）も取得しています。
              </p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_attention.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>法令チェック</h3>
              <p>特定の法令に関するSDSのみを簡単にリストアップ出来ます</p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_clock.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>SDS更新アラート</h3>
              <p>
                最新の改訂から特定年数が経過したら教えてくれます<br />年数は自由に設定いただけます
              </p>
            </div>
          </div>
        </div>
      </div>
      <div class="bg-circle digitization--bg1"></div>
      <div class="bg-circle digitization--bg2"></div>
      <div class="bg-circle digitization--bg3"></div>
      <div class="bg-circle digitization--bg4"></div>
      <div class="bg-circle digitization--bg5"></div>
      <div class="bg-circle digitization--bg6"></div>
      <div class="bg-circle digitization--bg7"></div>
      <div class="bg-circle digitization--bg8"></div>
    </section>

    <section class="choose" id="s04">
      <div class="choose--wrap">
        <h2>選ばれる理由は、安心の精度99%</h2>
        <p class="choose--read">
          データ化精度は99%を実現、専門スタッフが念入りなチェックを行います
        </p>

        <div class="choose--point">
          <div class="choose--point--section choose--point--section_1">
            <h3>SDSアップロード</h3>
            <p>
              操作は簡単、SDSをアップロードするだけ<br />一度に複数枚も一括でアップできます
            </p>
          </div>
          <div class="choose--point--section choose--point--section_2">
            <h3>AI-OCR</h3>
            <p>SDS専用に用意したOCRエンジンが各章からデータを抽出</p>
          </div>
          <div class="choose--point--section choose--point--section_3">
            <h3>人力チェック</h3>
            <p>化学の知識を持った専門スタッフが各項目をしっかり目で確認</p>
          </div>
        </div>
      </div>
      <div class="bg-circle choose--bg1"></div>
      <div class="bg-circle choose--bg2"></div>
    </section>

    <section class="price" id="s05">
      <div class="price--wrap">
        <h2>まずは無料でお試しください</h2>
        <p>
          無料体験は企業単位ではなく、部署や担当者単位で体験いただけますのでお気軽にお試しください
        </p>

        <div class="price--cose">
          <div class="price--cose--section price--cose--section_1">
            <h3>トライアル</h3>
            <p class="price--cose--read">
              まずは試してみたい方へ<br />SDSを10枚まで無料でデータ化出来ます
            </p>
            <p class="price--cose--month">¥0 /月</p>

            <hr />

            <h4>アップロード可能枚数</h4>
            <p class="price--cose--detail">10枚まで</p>

            <h4>ご利用可能ユーザー数</h4>
            <p class="price--cose--detail">10名まで</p>

            <h4>SDS保存期間</h4>
            <p class="price--cose--detail">２週間</p>

            <p class="price--cose--button">
              <router-link to="/signup" class="button"
                >無料で試してみる</router-link
              >
            </p>
          </div>

          <div class="price--cose--section price--cose--section_2">
            <h3>スターター</h3>
            <p class="price--cose--read">
              中小規模の組織向けプラン<br />すべての機能をご利用いただけます
            </p>
            <p class="price--cose--month">¥40,000 /月</p>

            <hr />

            <h4>アップロード可能枚数</h4>
            <p class="price--cose--detail">1,000枚まで</p>

            <h4>ご利用可能ユーザー数</h4>
            <p class="price--cose--detail">上限なし</p>

            <h4>SDS保存期間</h4>
            <p class="price--cose--detail">無期限</p>

            <p class="price--cose--button">
              <a
                href="https://goodmoneyger.zendesk.com/hc/ja/requests/new"
                target="_blank"
                class="button button_line"
                >お問い合わせ</a
              >
            </p>
          </div>

          <div class="price--cose--section price--cose--section_3">
            <h3>ビジネス</h3>
            <p class="price--cose--read">
              本格的にSDS管理を行う企業におすすめ<br />すべての機能をご利用いただけます
            </p>
            <p class="price--cose--month">¥100,000 /月</p>

            <hr />

            <h4>アップロード可能枚数</h4>
            <p class="price--cose--detail">10,000枚まで</p>

            <h4>ご利用可能ユーザー数</h4>
            <p class="price--cose--detail">上限なし</p>

            <h4>SDS保存期間</h4>
            <p class="price--cose--detail">無期限</p>

            <p class="price--cose--button">
              <a
                href="https://goodmoneyger.zendesk.com/hc/ja/requests/new"
                target="_blank"
                class="button button_line"
                >お問い合わせ</a
              >
            </p>
          </div>
        </div>
      </div>
      <div class="bg-circle price--bg1"></div>
      <div class="bg-circle price--bg2"></div>
      <div class="bg-circle price--bg3"></div>
      <div class="bg-circle price--bg4"></div>
      <div class="bg-circle price--bg5"></div>
      <div class="bg-circle price--bg6"></div>
      <div class="bg-circle price--bg7"></div>
    </section>
  </main>
</template>

<script setup lang="ts"></script>

<style>
.testimonial-wrapper {
  margin-top: 10px;
}
.testimonial-wrapper img {
  height: 25px;
  margin-right: 20px;
  margin-bottom: 10px;
}
</style>
