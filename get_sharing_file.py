import argparse
from Google import Create_Service


CLIENT_SECRET_FILE = 'credentials.json' 
API_NAME  = 'drive' 
API_VERSION = 'v3' 
SCOPES = ['https://www.googleapis.com/auth/drive'] 
def main():
    parser = argparse.ArgumentParser(description='Этот скрипт позволяет ссылки с доступами с файлами ID которой надо передать')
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
        permission = {
            'type': 'anyone',
            'role': 'reader'
        }
        service.permissions().create(fileId=existing_files[file],body=permission).execute()
        response_share_link = service.files().get(fileId=existing_files[file],fields='webViewLink').execute()
        print(response_share_link['webViewLink'])
        
if __name__ == '__main__':
    main()