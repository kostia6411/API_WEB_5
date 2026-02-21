from googleapiclient.http import MediaIoBaseDownload
from Google import Create_Service
import io
import os
import argparse


CLIENT_SECRET_FILE = 'credentials.json' 
API_NAME  = 'drive' 
API_VERSION = 'v3'
SCOPES = ['https://www.googleapis.com/auth/drive'] 


def main():
    parser = argparse.ArgumentParser(description='Этот скрипт позволяет скачать файлы с диска по ID папки')
    parser.add_argument('--folder_id', type=str, help='Добавьте id вашей папки', default='1xhHWDxsECRH6Hmge_SHkq7qNR5gX9jYS')
    args = parser.parse_args()

    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)

    results = service.files().list(
    pageSize=10,
    fields="files(id, name)",
    q=f"'{args.folder_id}' in parents"
    ).execute()

    existing_files = {item['name']: item['id'] for item in results.get('files', [])}

    for file in existing_files:
        request = service.files().get_media(fileId=existing_files[file])
        filepath = os.path.join('download', file)
        fh = io.BytesIO()
        downloader = MediaIoBaseDownload(fh, request)
        done = False
        while done is False:
            status, done = downloader.next_chunk()
            print ("Download %d%%." % int(status.progress() * 100))
        fh.seek(0)
        with open(filepath, 'wb') as f:
            f.write(fh.read())
        print(f'Скачан файл {file}')


if __name__ == '__main__':
    main()