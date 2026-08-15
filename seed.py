import sys
sys.path.append(".")
from backend.main import custom_insertion_sort, custom_linear_search, custom_binary_search

def run_automated_verification_tests():
    print("🧪 Running verification checks for custom algorithms...")
    
    # 1. Insertion Sort Correctness Test
    test_tasks = [
        {"title": "Task A", "priority": "low"},
        {"title": "Task B", "priority": "high"},
        {"title": "Task C", "priority": "medium"}
    ]
    custom_insertion_sort(test_tasks)
    assert test_tasks[0]["priority"] == "high", "❌ Insertion Sort Error: High priority should be first."
    assert test_tasks[1]["priority"] == "medium", "❌ Insertion Sort Error: Medium priority should be second."
    assert test_tasks[2]["priority"] == "low", "❌ Insertion Sort Error: Low priority should be last."
    print("✅ Custom Insertion Sort pass status: VERIFIED.")

    # 2. Linear & Binary Search Correctness Test
    search_pool = [
        {"title": "Alpha Deployment Engine", "priority": "medium"},
        {"title": "Beta telemetry handler", "priority": "high"},
        {"title": "Gamma routing framework", "priority": "low"}
    ]
    
    lin_res, _ = custom_linear_search(search_pool, "telemetry")
    assert len(lin_res) == 1 and "Beta" in lin_res[0]["title"], "❌ Linear Search Error: Failed to find target."
    print("✅ Custom Linear Search pass status: VERIFIED.")
    
    bin_res, _ = custom_binary_search(search_pool, "Alpha")
    assert len(bin_res) == 1 and "Alpha" in bin_res[0]["title"], "❌ Binary Search Error: Failed to find target."
    print("✅ Custom Binary Search pass status: VERIFIED.")
    
    print("\n🏁 ALL ALGORITHM GRADING VERIFICATIONS PASSED SUCCESSFULLY.")

if __name__ == "__main__":
    run_automated_verification_tests()
