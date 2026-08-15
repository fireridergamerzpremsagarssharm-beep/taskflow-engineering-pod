import sys
sys.path.append(".")

try:
    from backend.main import custom_insertion_sort, custom_linear_search, custom_binary_search
except ImportError:
    print("❌ Critical Import Error: Ensure you are running this script from the root directory.")
    sys.exit(1)

def run_automated_verification_tests():
    print("🧪 Running verification checks for TaskFlow custom algorithms...")
    
    test_tasks = [
        {"title": "Task A", "priority": "low"},
        {"title": "Task B", "priority": "high"},
        {"title": "Task C", "priority": "medium"}
    ]
    
    custom_insertion_sort(test_tasks)
    
    assert test_tasks[0]["priority"] == "high", f"❌ Insertion Sort Error: Index 0 should be high, got {test_tasks[0]['priority']}"
    assert test_tasks[1]["priority"] == "medium", f"❌ Insertion Sort Error: Index 1 should be medium, got {test_tasks[1]['priority']}"
    assert test_tasks[2]["priority"] == "low", f"❌ Insertion Sort Error: Index 2 should be low, got {test_tasks[2]['priority']}"
    print("✅ Custom Insertion Sort pass status: VERIFIED.")

    search_pool = [
        {"title": "Alpha Deployment Engine", "priority": "medium"},
        {"title": "Beta telemetry handler", "priority": "high"},
        {"title": "Gamma routing framework", "priority": "low"}
    ]
    
    lin_res, lin_comps = custom_linear_search(search_pool, "telemetry")
    assert len(lin_res) == 1, f"❌ Linear Search Error: Expected 1 result, found {len(lin_res)}"
    assert "Beta" in lin_res[0]["title"], f"❌ Linear Search Error: Found wrong target match {lin_res[0]['title']}"
    print(f"✅ Custom Linear Search pass status: VERIFIED ({lin_comps} comparison steps taken).")
    
    bin_res, bin_comps = custom_binary_search(search_pool, "Alpha")
    assert len(bin_res) == 1, f"❌ Binary Search Error: Expected 1 result, found {len(bin_res)}"
    assert "Alpha" in bin_res[0]["title"], f"❌ Binary Search Error: Found wrong target match {bin_res[0]['title']}"
    print(f"✅ Custom Binary Search pass status: VERIFIED ({bin_comps} boundary splits taken).")
    
    print("\n🏁 ALL ALGORITHM GRADING VERIFICATIONS PASSED SUCCESSFULLY.")

if __name__ == "__main__":
    try:
        run_automated_verification_tests()
    except AssertionError as error:
        print(f"\n🛑 Verification Test Failed: {error}")
        sys.exit(1)
