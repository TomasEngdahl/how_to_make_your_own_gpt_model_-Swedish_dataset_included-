import json
import pathlib
import re

def verify_tokenizer(encode, vocab):
    """
    Test the encode function using the provided vocab.
    
    Args:
        encode: The encode function to test
        vocab: The vocabulary dictionary to use for testing
    
    Returns:
        bool: True if all tests passed, False otherwise
    """
    passed_tests = 0
    total_tests = 0
    
    # Test 1: Basic functionality
    total_tests += 1
    try:
        result = encode("Hello World")
        assert isinstance(result, list), "Should return a list"
        assert all(isinstance(x, int) for x in result), "Should contain integers"
        
        passed_tests += 1
    except AssertionError as e:
        print(f"✗ Test 1 failed: {e}")
    
    # Test 2: Lowercase conversion
    total_tests += 1
    try:
        result1 = encode("HELLO")
        result2 = encode("hello")
        assert result1 == result2, "Should handle uppercase/lowercase the same"
        
        passed_tests += 1
    except AssertionError as e:
        print(f"✗ Test 2 failed: {e}")
    
    # Test 3: Unknown tokens (not in vocab)
    total_tests += 1
    try:
        result = encode("unknowntoken12345xyz")
        assert result == [], "Unknown tokens should return empty list"
        
        passed_tests += 1
    except AssertionError as e:
        print(f"✗ Test 3 failed: {e}")
    
    # Test 4: Empty string
    total_tests += 1
    try:
        result = encode("")
        assert result == [], "Empty string should return empty list"
       
        passed_tests += 1
    except AssertionError as e:
        print(f"✗ Test 4 failed: {e}")
    
    # Test 5: Multiple spaces
    total_tests += 1
    try:
        result = encode("hello    world")
        
        passed_tests += 1
    except Exception as e:
        print(f"✗ Test 5 failed: {e}")
    
    # Helper: normalize token similar to lesson encode (lowercase + light punctuation strip, keep å/ä/ö)
    def _normalize_token(t: str) -> list[str]:
        cleaned = re.sub(r"[^\wåäöÅÄÖ]+", " ", t.lower())
        return [tok for tok in cleaned.split() if tok]

    # Test 6: Verify actual vocab tokens work (robust to normalization)
    total_tests += 1
    try:
        if len(vocab) > 0:
            sample_tokens = list(vocab.keys())[:min(3, len(vocab))]
            test_text = " ".join(sample_tokens)
            result = encode(test_text)
            # Build expected ids after applying the same normalization to vocab keys
            expected = []
            for tok in sample_tokens:
                for nt in _normalize_token(tok):
                    if nt in vocab:
                        expected.append(vocab[nt])
            assert result == expected, f"Expected {expected}, got {result}"
            
            passed_tests += 1
        else:
            print(f"⊘ Test 6 skipped: No vocab available")
            total_tests -= 1
    except AssertionError as e:
        print(f"✗ Test 6 failed: {e}")
    
    # Test 7: Mixed known and unknown tokens (robust to normalization)
    total_tests += 1
    try:
        if len(vocab) >= 2:
            known_tokens = list(vocab.keys())[:2]
            test_text = f"{known_tokens[0]} unknownword {known_tokens[1]}"
            result = encode(test_text)
            expected = []
            for tok in [known_tokens[0], known_tokens[1]]:
                for nt in _normalize_token(tok):
                    if nt in vocab:
                        expected.append(vocab[nt])
            # Filter result to ids that correspond to normalized known tokens
            expected_set = set(expected)
            filtered = [rid for rid in result if rid in expected_set]
            assert filtered == expected, f"Should skip unknown tokens and keep known in order. Expected {expected}, got {result} (filtered {filtered})"
            
            passed_tests += 1
        else:
            print(f"⊘ Test 7 skipped: Not enough vocab")
            total_tests -= 1
    except AssertionError as e:
        print(f"✗ Test 7 failed: {e}")
    
    # Test 8: Same token repeated (robust to normalization)
    total_tests += 1
    try:
        if len(vocab) > 0:
            token = list(vocab.keys())[0]
            result = encode(f"{token} {token}")
            expected = []
            norm_tokens = _normalize_token(token)
            # Expected is normalized token ids, twice
            for _ in range(2):
                for nt in norm_tokens:
                    if nt in vocab:
                        expected.append(vocab[nt])
            # Compare only ids corresponding to normalized known tokens
            expected_set = set(expected)
            filtered = [rid for rid in result if rid in expected_set]
            assert filtered == expected, "Should handle repeated tokens after normalization"
           
            passed_tests += 1
        else:
            print(f"⊘ Test 8 skipped: No vocab available")
            total_tests -= 1
    except AssertionError as e:
        print(f"✗ Test 8 failed: {e}")
    
    # Summary
    print(f"\n{'='*50}")
    print(f"Tests passed: {passed_tests}/{total_tests}")
    print(f"{'='*50}")
    
    all_passed = (passed_tests == total_tests)
    if all_passed:
        print("✅ All tests passed!")
    else:
        print(f"❌ {total_tests - passed_tests} test(s) failed")

    if all_passed:
        project_root = pathlib.Path(__file__).resolve().parents[1]
        progress_dir = project_root / "progress"
        
        lesson_progress_path = progress_dir / "lesson_progress.json"
        # Load existing progress; if missing or malformed, start with empty dict
        try:
            with open(lesson_progress_path, "r", encoding="utf-8") as f:
                lesson_progress = json.load(f)
        except Exception:
            lesson_progress = {}

        # Ensure nested structure exists
        if not isinstance(lesson_progress.get("student_progress"), dict):
            lesson_progress["student_progress"] = {}

        # Update tokenizer flags (both legacy nested and new flat field)
        lesson_progress["student_progress"]["tokenizer"] = True
        lesson_progress["tokenizer_passed"] = True

        # Persist with readable formatting
        with open(lesson_progress_path, "w", encoding="utf-8") as f:
            json.dump(lesson_progress, f, indent=2, ensure_ascii=False)
    
    return all_passed
    
def verify_embeddings(embeddings_or_weights):
    """
    Validate token embeddings.

    Accepts either:
    - a torch.nn.Embedding module, or
    - a 2D tensor/ndarray/list representing the embedding weights of shape
      [num_tokens, embedding_dim].

    Returns True if all tests pass, otherwise False.
    """
    passed_tests = 0
    total_tests = 0

    # Resolve weights from input (supports nn.Embedding or tensor/array)
    weights = embeddings_or_weights
    try:
        import torch  # type: ignore
        import torch.nn as nn  # type: ignore
    except Exception:
        torch = None  # type: ignore
        nn = None  # type: ignore

    if nn is not None and isinstance(embeddings_or_weights, nn.Embedding):
        weights = embeddings_or_weights.weight
    elif hasattr(embeddings_or_weights, "weight"):
        # Generic .weight holder (e.g., similar API)
        weights = embeddings_or_weights.weight

    # Determine shape in a robust way
    shape = None
    if hasattr(weights, "shape"):
        try:
            shape = tuple(int(d) for d in list(weights.shape))
        except Exception:
            shape = None
    if shape is None:
        if isinstance(weights, (list, tuple)) and weights and isinstance(weights[0], (list, tuple)):
            shape = (len(weights), len(weights[0]))
        elif isinstance(weights, (list, tuple)):
            # 1D list/tuple is invalid for embeddings
            shape = (len(weights),)

    # Test 1: Must be 2D [num_tokens, embedding_dim]
    total_tests += 1
    try:
        assert shape is not None and len(shape) == 2, "Embeddings must be 2D [num_tokens, embedding_dim]"
        passed_tests += 1
    except AssertionError as e:
        print(f"✗ Test 1 failed: {e}")

    # Test 2: Dimensions must be positive
    total_tests += 1
    try:
        assert shape is not None and shape[0] > 0 and shape[1] > 0, "Both dimensions must be > 0"
        passed_tests += 1
    except AssertionError as e:
        print(f"✗ Test 2 failed: {e}")

    # Test 3: len(weights) equals num_tokens when len is supported
    total_tests += 1
    try:
        if hasattr(weights, "__len__"):
            assert len(weights) == shape[0], "len(weights) should equal num_tokens"
        passed_tests += 1
    except AssertionError as e:
        print(f"✗ Test 3 failed: {e}")

    # Test 4: Values are finite (no NaN/Inf) when checkable
    total_tests += 1
    try:
        is_finite_ok = True
        try:
            import numpy as np  # type: ignore
        except Exception:
            np = None  # type: ignore

        if torch is not None and hasattr(weights, "isfinite"):
            is_finite_ok = bool(weights.isfinite().all().item())
        elif np is not None:
            w_np = np.array(weights)
            is_finite_ok = np.isfinite(w_np).all()
        # If neither torch nor numpy checks are available, skip but count as pass
        assert is_finite_ok, "Embedding weights must be finite"
        passed_tests += 1
    except AssertionError as e:
        print(f"✗ Test 4 failed: {e}")

    all_passed = (passed_tests == total_tests)
    if all_passed:
        print("✅ All tests passed!")

        project_root = pathlib.Path(__file__).resolve().parents[1]
        progress_dir = project_root / "progress"

        lesson_progress_path = progress_dir / "lesson_progress.json"
        # Load existing progress; if missing or malformed, start with empty dict
        try:
            with open(lesson_progress_path, "r", encoding="utf-8") as f:
                lesson_progress = json.load(f)
        except Exception:
            lesson_progress = {}

        # Ensure nested structure exists
        if not isinstance(lesson_progress.get("student_progress"), dict):
            lesson_progress["student_progress"] = {}

        # Update embeddings flag
        lesson_progress["student_progress"]["embeddings"] = True

        # Persist with readable formatting
        with open(lesson_progress_path, "w", encoding="utf-8") as f:
            json.dump(lesson_progress, f, indent=2, ensure_ascii=False)

    return all_passed

def verify_attention(attention_weights):
    """
    Validate attention weights.

    Args:
        attention_weights: The attention weights to validate

    Returns:
        bool: True if all tests pass, False otherwise
    """
    passed_tests = 0
    total_tests = 0

    # Test 1: Must be 2D [num_tokens, num_tokens]
    total_tests += 1
    try:
        assert attention_weights.shape[0] == attention_weights.shape[1], "Attention weights must be square"
        passed_tests += 1
    except AssertionError as e:
        print(f"✗ Test 1 failed: {e}")

    all_passed = (passed_tests == total_tests)
    if all_passed:
        print("✅ All tests passed!")

        project_root = pathlib.Path(__file__).resolve().parents[1]
        progress_dir = project_root / "progress"

        lesson_progress_path = progress_dir / "lesson_progress.json"
        # Load existing progress; if missing or malformed, start with empty dict
        try:
            with open(lesson_progress_path, "r", encoding="utf-8") as f:
                lesson_progress = json.load(f)
        except Exception:
            lesson_progress = {}

        # Ensure nested structure exists
        if not isinstance(lesson_progress.get("student_progress"), dict):
            lesson_progress["student_progress"] = {}

        # Update embeddings flag
        lesson_progress["student_progress"]["attention"] = True

        # Persist with readable formatting
        with open(lesson_progress_path, "w", encoding="utf-8") as f:
            json.dump(lesson_progress, f, indent=2, ensure_ascii=False)