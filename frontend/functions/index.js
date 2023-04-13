const functions = require('firebase-functions');
const express = require('express');
const requestIp = require('request-ip');
const is = require('is_js');

const allowedIp = process.env.ALLOWEDIP;

const app = express();

// メンテナンス関係ファイルの配信
app.use(express.static(__dirname + '/dist/maintenance/'));
// メンテナンスページの配信
app.all('/*', (req, res, next) => {
  // IPアドレスを取得
  var clientIp = req.headers['fastly-client-ip']
  if(!is.ip(clientIp)) {
    //fastly-client-ipがない場合は、x-forwarded-forを取得
    if(is.ip(req.headers['x-forwarded-for'])) {
      clientIp = req.headers['x-forwarded-for']
    } else {
      //x-forwarded-forがない場合は、request-ipを取得
      clientIp = requestIp.getClientIp(req);
    }
  }
  // 許可IP以外はメンテナンスページを表示
  if(clientIp === allowedIp) {
    next();
  } else {
    res.sendFile(__dirname + '/dist/maintenance/maintenance.html');
  }
});
// 静的ファイルの配信
app.use(express.static(__dirname + '/dist/'));
exports.firebaseAuth = functions.https.onRequest(app);
