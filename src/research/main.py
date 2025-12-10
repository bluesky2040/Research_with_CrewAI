#!/usr/bin/env python
import os
import sys
import warnings

from datetime import datetime

from research.crew import Research

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# 이 메인 파일은 크루를 로컬에서 실행하기 위한 용도이므로
# 불필요한 로직 추가는 자제하세요.
# 테스트할 입력을 아래에 넣으면 태스크와 에이전트 정보가 자동으로
# 치환됩니다.

def run():
    """
    리서치 크루를 실행합니다.
    """

    # 결과를 저장할 디렉터리를 생성합니다.
    os.makedirs('output', exist_ok=True)

    # 분석할 주제 설정
    inputs = {
        'topic': 'AI LLMs',
        'current_year': str(datetime.now().year-1)
    }

    try:
        # 크루 실행
        Research().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"크루 실행 중 오류가 발생했습니다: {e}")


def train():
    """
    지정한 횟수만큼 크루를 학습합니다.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        Research().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"크루 학습 중 오류가 발생했습니다: {e}")

def replay():
    """
    특정 태스크부터 크루 실행을 재생합니다.
    """
    try:
        Research().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"크루 재생 중 오류가 발생했습니다: {e}")

def test():
    """
    크루 실행을 테스트하고 결과를 반환합니다.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        Research().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"크루 테스트 중 오류가 발생했습니다: {e}")

def run_with_trigger():
    """
    트리거 페이로드와 함께 크루를 실행합니다.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("트리거 페이로드가 제공되지 않았습니다. JSON 페이로드를 인수로 전달하세요.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("인수로 전달된 JSON 페이로드가 올바르지 않습니다")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = Research().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"트리거를 포함한 크루 실행 중 오류가 발생했습니다: {e}")
