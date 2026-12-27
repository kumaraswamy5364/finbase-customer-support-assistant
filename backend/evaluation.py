
from backend.rag_pipeline import ask_question

test_questions = [
    "What happens if a UPI transaction fails but money is debited?",
    "What are the benefits of fixed deposits?",
    "What documents are required for KYC?",
    "How can a customer apply for a personal loan?",
    "What should a customer do if a credit card is lost?",
    "Who won the FIFA World Cup in 2018?"
]

def run_evaluation():
    print("=" * 60)
    print("FINBASE RAG EVALUATION")
    print("=" * 60)

    for index, question in enumerate(test_questions, start=1):
        print(f"\nTest {index}: {question}")

        try:
            result = ask_question(question)

            print("\nGenerated Answer:")
            print(result["answer"])

            print("\nRetrieved Sources:")
            if result["sources"]:
                for source in result["sources"]:
                    print(
                        f'- {source["file"]}, Page {source["page"]}'
                    )
            else:
                print("No sources retrieved.")

        except Exception as error:
            print("Evaluation error:", error)

        print("-" * 60)

if __name__ == "__main__":
    run_evaluation()
