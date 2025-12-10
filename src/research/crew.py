from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import SerperDevTool  # 웹 검색을 위한 도구

# 크루 시작 전후로 코드 스니펫을 실행하려면
# @before_kickoff 및 @after_kickoff 데코레이터를 사용할 수 있습니다.
# 참고: https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class Research():
    """포괄적인 주제 분석 및 보고를 위한 리서치 크루"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # YAML 설정 파일 안내:
    # 에이전트: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # 태스크: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # 에이전트에 툴을 추가하려면 다음 문서를 참고하세요:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def researcher(self) -> Agent:
        # 선임 연구 전문가 에이전트: SerperDevTool을 사용해 웹 검색을 수행합니다.
        return Agent(
            config=self.agents_config['researcher'],  # agents.yaml의 researcher 설정을 사용
            verbose=True,
            tools=[SerperDevTool()]  # 필요한 경우 추가 도구를 여기에 더합니다.
        )

    @agent
    def reporting_analyst(self) -> Agent:
        # 데이터 분석가 및 보고서 작성자 에이전트: 연구 결과를 분석하여 보고서를 작성합니다.
        return Agent(
            config=self.agents_config['reporting_analyst'], # agents.yaml의 reporting_analyst 설정을 사용
            verbose=True
        )

    # 구조화된 태스크 출력, 태스크 의존성, 콜백에 대한 더 많은 정보는
    # 다음 문서를 확인하세요:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # tasks.yaml의 research_task 설정을 사용
        )

    @task
    def reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config['reporting_task'], # tasks.yaml의 reporting_task 설정을 사용
            output_file='output/report.md'
        )

    @crew
    def crew(self) -> Crew:
        """리서치 크루를 생성합니다"""
        # 크루에 지식 소스를 추가하는 방법은 다음 문서를 참고하세요:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # @agent 데코레이터가 반환하는 에이전트 목록
            tasks=self.tasks, # @task 데코레이터가 반환하는 태스크 목록
            process=Process.sequential, # 태스크를 순차적으로 실행
            verbose=True,
            # process=Process.hierarchical, # 계층형 프로세스를 사용하려면: https://docs.crewai.com/how-to/Hierarchical/
        )
