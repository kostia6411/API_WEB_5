from Google import Create_Service 
from googleapiclient.http import MediaFileUpload
from os import walk, path
import mimetypes
import argparse


CLIENT_SECRET_FILE = 'credentials.json' 
API_NAME  = 'drive' 
API_VERSION = 'v3' 
SCOPES = ['https://www.googleapis.com/auth/drive'] 

def main():
    parser = argparse.ArgumentParser(description='Этот скрипт позволяет загрузить файлы на Google диска по ID папки')
    parser.add_argument('--folder_id', type=str, help='Добавьте id вашей папки', default='1xhHWDxsECRH6Hmge_SHkq7qNR5gX9jYS')
    parser.add_argument('--folder_name', type=str, help='Добавьте имя вашей папки', default='Google')
    args = parser.parse_args()
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)

    results = service.files().list(
    pageSize=10,
    fields="files(id, name)",
    q=f"'{args.folder_id}' in parents"
    ).execute()

    existing_files = {item['name']: item['id'] for item in results.get('files', [])}

    for root, dirs, files in walk(args.folder_name):
        for filename in files:
            file_path = path.join(root, filename)
            mime_type, _ = mimetypes.guess_type(file_path)
            if mime_type is None:
                mime_type = 'application/octet-stream'
            media = MediaFileUpload(file_path, mimetype=mime_type, resumable=True)
            file_metadata = {
                    'name': filename,
                    'parents': [args.folder_id]
                }
            if not filename in existing_files:
                service.files().create(
                    body=file_metadata,
                    media_body=media,
                    fields='id'
                ).execute()
                print(f"Загружен: {filename}")
            else:
                service.files().update(
                    fileId = existing_files[filename],
                    media_body=media
                ).execute()
                print(f"Обновлён: {filename}")

if __name__ == '__main__':
    main()