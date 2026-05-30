import json
import os

# 교수님이 요구하신 분류를 위한 가짜 이메일 데이터함
DUMMY_EMAILS = [
    {
        "sender_name": "스팸광고",
        "email": "spam@ad.com",
        "title": "대박 최저금리 대출 안내",
        "content": "지금 바로 링크를 눌러 대출 신청하세요...",
        "thread_id": "thread_001"
    },
    {
        "sender_name": "김미영 대리",
        "email": "miyoung@company.com",
        "title": "Q1 예산안 확정 요청",
        "content": "대리님, 이번 분기 예산안 확인 후 선택해 주세요.",
        "thread_id": "thread_002"
    },
    {
        "sender_name": "팀장님",
        "email": "boss@company.com",
        "title": "다음 주 월요일 미팅 가능?",
        "content": "월요일 오전 10시에 회의실에서 보세.",
        "thread_id": "thread_003"
    },
    {
        "sender_name": "알림봇",
        "email": "noreply@server.com",
        "title": "[알림] 정기 점검 완료",
        "content": "새벽 정기 점검이 정상 완료되었습니다.",
        "thread_id": "thread_004"
    }
]

# 내 현재 일정 (일정 충돌 확인용)
MY_SCHEDULE = [
    {"event": "팀 주간 회의", "time": "월요일 오전 10시"}
]

# 스팸 목록 저장용 JSON 파일 경로
SPAM_DB_FILE = "spam_senders.json"

# 파일이 없으면 자동으로 만들어주는 설정
if not os.path.exists(SPAM_DB_FILE):
    with open(SPAM_DB_FILE, "w", encoding="utf-8") as f:
        json.dump(["known-spam@block.com"], f, ensure_ascii=False, indent=4)

def save_spam_list(email):
    with open(SPAM_DB_FILE, "r", encoding="utf-8") as f:
        spam_list = json.load(f)
    if email not in spam_list:
        spam_list.append(email)
        with open(SPAM_DB_FILE, "w", encoding="utf-8") as f:
            json.dump(spam_list, f, ensure_ascii=False, indent=4)
    return f"{email} 주소가 스팸 DB 목록에 자동으로 추가되었습니다."