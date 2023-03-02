export interface WebhookData {
  blocks: {
    type: string;
    text: {
      type: string;
      text: string;
    };
  }[];
}

export const send = (url: string, payload: WebhookData): void => {
  const xml = new XMLHttpRequest();
  xml.open('POST', url, false);
  xml.setRequestHeader(
    'content-type',
    'application/x-www-form-urlencoded;charset=UTF-8'
  );
  xml.send(`payload=${JSON.stringify(payload)}`);
};
