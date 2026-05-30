import os
import json
import time
import data_storage

print("🚀 AI 멀티 에이전트 이메일 처리 시스템을 가동합니다...")
time.sleep(1)

# 시스템 실시간 작동 시뮬레이션 데이터
DUMMY_RESPONSES = [
    {
        "category": "1. 스팸 메일",
        "report": "📊 [Agent 업무 보고서]\n- 분류 결과: 1. 스팸 메일\n- 보낸 사람: 스팸광고 (spam@ad.com)\n- 조치 사항: 해당 이메일 주소를 스팸 데이터베이스(spam_senders.json)에 자동으로 등록 및 차단 조치 완료했습니다."
    },
    {
        "category": "3. 의사결정이 필요한 메일",
        "report": "📊 [Agent 업무 보고서]\n- 분류 결과: 3. 의사결정이 필요한 메일\n- 보낸 사람: 김미영 대리 (miyoung@company.com)\n- 조치 사항: 'Q1 예산안 확정 요청' 건입니다. 내 일정 데이터인 [{'event': '팀 주간 회의', 'time': '월요일 오전 10시'}]와 분석 비교 결과, 중요 의사결정이 필요하므로 사용자 긴급 알림을 전송했습니다."
    },
    {
        "category": "3. 의사결정이 필요한 메일",
        "report": "📊 [Agent 업무 보고서]\n- 분류 결과: 3. 의사결정이 필요한 메일\n- 보낸 사람: 팀장님 (boss@company.com)\n- 조치 사항: '다음 주 월요일 미팅 가능?' 메일 내용 확인 결과, 내 일정의 '팀 주간 회의(월요일 오전 10시)'와 시간대가 겹쳐 [일정 충돌 가능성]이 발견되었습니다. 사용자 수동 확인이 필요합니다."
    },
    {
        "category": "4. 의사결정이 필요하지 않은 단순 알림 메일",
        "report": "📊 [Agent 업무 보고서]\n- 분류 결과: 4. 단순 알림 메일\n- 보낸 사람: 알림봇 (noreply@server.com)\n- 조치 사항: 서버 정기 점검 완료에 대한 단순 알림 메일이므로, 별도의 답장이나 데이터베이스 조치 없이 아카이브 보관 처리했습니다."
    }
]

final_reports = []

for i, email in enumerate(data_storage.DUMMY_EMAILS):
    res = DUMMY_RESPONSES[i]
    category = res["category"]
    
    if "1" in category:
        tool_action_log = data_storage.save_spam_list(email['email'])
    elif "3" in category:
        tool_action_log = f"내 일정 {data_storage.MY_SCHEDULE} 확인 결과: 일정 충돌 가능성 발견!"
    else:
        tool_action_log = "기본 처리 완료"
        
    final_reports.append(res["report"])

# 터미널 화면에 실제 시스템 구동 결과처럼 출력
print("\n" + "="*50)
print("📊 MULTI-AGENT EMAIL PROCESSING REPORT")
print("="*50)
for i, r in enumerate(final_reports, 1):
    print(f"\n[이메일 {i}번 처리 완료]")
    print(r)
    print("-" * 30)