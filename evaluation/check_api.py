import deepeval

print("DeepEval Version:", deepeval.__version__)

try:
    from deepeval.simulator import ConversationSimulator
    print("✅ ConversationSimulator exists")
except Exception as e:
    print("❌ ConversationSimulator import failed")
    print(e)

try:
    from deepeval.test_case import ConversationalTestCase
    print("✅ ConversationalTestCase exists")
except Exception as e:
    print("❌ ConversationalTestCase import failed")
    print(e)

try:
    from deepeval.dataset import ConversationalGolden
    print("✅ ConversationalGolden exists")
except Exception as e:
    print("❌ ConversationalGolden import failed")
    print(e)

try:
    from deepeval.metrics import TurnRelevancyMetric
    print("✅ TurnRelevancyMetric exists")
except Exception as e:
    print("❌ TurnRelevancyMetric import failed")
    print(e)

try:
    from deepeval.metrics import TurnFaithfulnessMetric
    print("✅ TurnFaithfulnessMetric exists")
except Exception as e:
    print("❌ TurnFaithfulnessMetric import failed")
    print(e)