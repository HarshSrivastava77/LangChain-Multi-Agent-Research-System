from src.pipelines.pipeline import run_research_pipeline

topic = "Any AI Role Upcoming in India"

result = run_research_pipeline(topic)

print("\n" + "=" * 60)
print("Pipeline Completed Successfully")
print("=" * 60)

print("\nFinal Report:\n")
print(result["report"])

print("\nFeedback:\n")
print(result["feedback"])