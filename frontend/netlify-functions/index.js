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
  var clientIp = req.headers['x-forwarded-for'] || req.connection.remoteAddress;

  // 許可IP以外はメンテナンスページを表示
  if (clientIp === allowedIp) {
    next();
  } else {
    res.sendFile(__dirname + '/dist/maintenance/maintenance.html');
  }
});

// 静的ファイルの配信
app.use(express.static(__dirname + '/dist/'));

exports.handler = async (event, context) => {
  const result = await app(event, context);
  return result;
};
