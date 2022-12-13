import { store } from '@/store/index';
import { dispatchAdminGetCompanyFileData } from '@/store/main/actions';
export const downloadPdfData = async (
  name: string,
  companyId: string,
  fileUuid: string
): Promise<void> => {
  const res = await dispatchAdminGetCompanyFileData(store, {
    companyId: companyId,
    fileUuid: fileUuid,
  });
  if (res) {
    let element = document.createElement('a');
    // @ts-ignore
    element.href = `data:application/pdf;base64,${res.data.data}`;
    element.download = name;
    element.target = '_blank';
    element.click();
  }
};
