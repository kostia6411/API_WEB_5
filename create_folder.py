from Google import Create_Service
import argparse


CLIENT_SECRET_FILE = 'credentials.json' 
API_NAME  = 'drive' 
API_VERSION = 'v3' 
SCOPES = ['https://www.googleapis.com/auth/drive'] 

def main():
    parser = argparse.ArgumentParser(description='Этот скрипт позволяет создавать папки в других папках при указании ID родительской папки')
    parser.add_argument('--folder_id', type=str, help='Добавьте id вашей папки', default='1gBCUdDFD01qHrmEfWYh4s4AfkdbvGZdD')
    parser.add_argument('--folder_name', type=str, help='Добавьте имя вашей папки', default='Google')
    args = parser.parse_args()
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)

    file_metadata = {
        'name': args.folder_name,
        'mimeType': 'application/vnd.google-apps.folder',
        'parents': [args.folder_id]
    }

    results = service.files().create(body=file_metadata).execute()

    existing_files = {item['name']: item['id'] for item in results.get('files', [])}
    
if __name__ == '__main__':
    main()
