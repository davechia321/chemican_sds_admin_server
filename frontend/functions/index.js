const functions = require('firebase-functions');
const express = require('express');
const requestIp = require('request-ip');
const is = require('is_js');

const allowedIp = process.env.ALLOWEDIP;

const app = express();

app.all('/*', (req, res, next) => {
  var clientIp = is.ip(req.headers['fastly-client-ip'])
    ? req.headers['fastly-client-ip']
    : requestIp.getClientIp(req);
  clientIp === allowedIp ? next() : res.send('Not Allowed');
});

app.use(express.static(__dirname + '/dist/'));
exports.firebaseAuth = functions.https.onRequest(app);
