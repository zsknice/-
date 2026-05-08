# multi_agent_learning_assistant.py

from typing import List, Dict
from abc import ABC, abstractmethod
import random
import datetime

# 假设我们有一个题库
QUESTION_BANK = [
    {"question": "2 + 2 =", "answer": "4", "topic": "Math"},
    {"question": "Capital of France?", "answer": "Paris", "topic": "Geography"},
    {"question": "Water formula?", "answer": "H2O", "topic": "Chemistry"},
]

# ----------------------------
# 定义基础 Agent 接口
# ----------------------------
class Agent(ABC):
    @abstractmethod
    def perform_task(self, data):
        pass

# ----------------------------
# 课前知识梳理 Agent
# ----------------------------
class KnowledgeOrganizer(Agent):
    def perform_task(self, topics: List[str]) -> Dict[str, str]:
        summary = {}
        for topic in topics:
            summary[topic] = f"这是 {topic} 的核心知识点总结..."
        return summary

# ----------------------------
# 习题讲解 Agent
# ----------------------------
class ExerciseExplainer(Agent):
    def perform_task(self, questions: List[Dict]) -> Dict[str, str]:
        explanations = {}
        for q in questions:
            explanations[q["question"]] = f"题目解析：{q['answer']} 的解题思路是..."
        return explanations

# ----------------------------
# 错题分析 Agent
# ----------------------------
class WrongAnswerAnalyzer(Agent):
    def perform_task(self, wrong_questions: List[Dict]) -> Dict[str, str]:
        analysis = {}
        for q in wrong_questions:
            analysis[q["question"]] = f"错题原因分析：常见错误是..."
        return analysis

# ----------------------------
# 个性化学习报告 Agent
# ----------------------------
class LearningReportGenerator(Agent):
    def perform_task(self, user_data: Dict) -> str:
        report = f"学习报告 ({datetime.date.today()}):\n"
        report += f"复习了 {len(user_data['topics'])} 个知识点\n"
        report += f"完成了 {len(user_data['answered_questions'])} 道题目\n"
        report += "建议强化题目:\n"
        for q in user_data.get("recommended_questions", []):
            report += f"- {q['question']}\n"
        return report

# ----------------------------
# 智能推荐 Agent
# ----------------------------
class SmartRecommender(Agent):
    def perform_task(self, answered_questions: List[Dict]) -> List[Dict]:
        # 简单逻辑：随机推荐 1-2 道题目作为强化
        return random.sample(QUESTION_BANK, k=min(2, len(QUESTION_BANK)))

# ----------------------------
# 协作系统
# ----------------------------
class MultiAgentLearningSystem:
    def __init__(self):
        self.organizer = KnowledgeOrganizer()
        self.explainer = ExerciseExplainer()
        self.analyzer = WrongAnswerAnalyzer()
        self.recommender = SmartRecommender()
        self.reporter = LearningReportGenerator()
    
    def run(self, user_topics: List[str], answered_questions: List[Dict], wrong_questions: List[Dict]):
        print("=== 课前知识梳理 ===")
        knowledge_summary = self.organizer.perform_task(user_topics)
        for topic, summary in knowledge_summary.items():
            print(f"{topic}: {summary}")
        
        print("\n=== 习题讲解 ===")
        explanations = self.explainer.perform_task(answered_questions)
        for q, exp in explanations.items():
            print(f"{q}: {exp}")
        
        print("\n=== 错题分析 ===")
        wrong_analysis = self.analyzer.perform_task(wrong_questions)
        for q, analysis in wrong_analysis.items():
            print(f"{q}: {analysis}")
        
        print("\n=== 智能题目推荐 ===")
        recommended = self.recommender.perform_task(answered_questions)
        for q in recommended:
            print(f"推荐题目: {q['question']}")
        
        print("\n=== 个性化学习报告 ===")
        user_data = {
            "topics": user_topics,
            "answered_questions": answered_questions,
            "recommended_questions": recommended
        }
        report = self.reporter.perform_task(user_data)
        print(report)

# ----------------------------
# 测试运行
# ----------------------------
if __name__ == "__main__":
    user_topics = ["Math", "Geography"]
    answered_questions = [
        {"question": "2 + 2 =", "answer": "4"},
        {"question": "Capital of France?", "answer": "Paris"}
    ]
    wrong_questions = [
        {"question": "Water formula?", "answer": "H2O"}
    ]
    
    system = MultiAgentLearningSystem()
    system.run(user_topics, answered_questions, wrong_questions)