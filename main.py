from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import os

SCOPES = [
    'https://www.googleapis.com/auth/documents',
    'https://www.googleapis.com/auth/drive'
]

def get_credentials():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return creds

def create_document_with_text(title, text):
    creds = get_credentials()
    service = build('docs', 'v1', credentials=creds)

    # 新規ドキュメント作成
    document = service.documents().create(
        body={'title': title}
    ).execute()

    document_id = document['documentId']
    print(f"ドキュメントID: {document_id}")
    print(f"URL: https://docs.google.com/document/d/{document_id}")

    # テキスト挿入
    requests = [
        {
            'insertText': {
                'location': {'index': 1},
                'text': text
            }
        }
    ]
    service.documents().batchUpdate(
        documentId=document_id,
        body={'requests': requests}
    ).execute()

    print("テキストを挿入しました！")

if __name__ == '__main__':
    create_document_with_text("APIテスト", "Hello, Google Docs API!")