
import csv
from main import triage_complaint

test_samples = [
    {"complaint": "The wheelchair has a loose brake at City Hospital.", "equipment": "Wheelchair", "urgency": "Medium", "hospital": "City Hospital"},
    {"complaint": "The MRI scanner is completely non-functional at Sunrise Hospital.", "equipment": "MRI Scanner", "urgency": "Critical", "hospital": "Sunrise Hospital"},
    {"complaint": "The monitor stand has a minor scratch at Green Hospital.", "equipment": "Patient Monitor Stand", "urgency": "Low", "hospital": "Green Hospital"},
    {"complaint": "The infusion pump repeatedly shows errors at Metro Hospital.", "equipment": "Infusion Pump", "urgency": "High", "hospital": "Metro Hospital"},
    {"complaint": "The X-ray machine is not switching on.", "equipment": "X-ray Machine", "urgency": "Critical", "hospital": "Not specified"},
    {"complaint": "The hospital bed remote is slightly damaged at City Hospital.", "equipment": "Hospital Bed", "urgency": "Medium", "hospital": "City Hospital"},
    {"complaint": "The ultrasound machine has a small cosmetic scratch.", "equipment": "Ultrasound Machine", "urgency": "Low", "hospital": "Not specified"},
    {"complaint": "The ventilator has stopped functioning at Sunrise Hospital.", "equipment": "Ventilator", "urgency": "Critical", "hospital": "Sunrise Hospital"},
    {"complaint": "The ECG machine display flickers occasionally at Metro Hospital.", "equipment": "ECG Machine", "urgency": "Medium", "hospital": "Metro Hospital"},
    {"complaint": "The sterilizer is not completing its cycles at Green Hospital.", "equipment": "Sterilizer", "urgency": "High", "hospital": "Green Hospital"},
    {"complaint": "The operating table adjustment system has completely failed at City Hospital.", "equipment": "Operating Table", "urgency": "Critical", "hospital": "City Hospital"},
    {"complaint": "The hospital wheelchair has a faded label.", "equipment": "Wheelchair", "urgency": "Low", "hospital": "Not specified"},
    {"complaint": "The laboratory centrifuge is making unusual noises at Metro Hospital.", "equipment": "Centrifuge", "urgency": "High", "hospital": "Metro Hospital"},
    {"complaint": "The patient monitor has a broken display at Sunrise Hospital.", "equipment": "Patient Monitor", "urgency": "High", "hospital": "Sunrise Hospital"},
    {"complaint": "The infusion pump casing has a small scratch.", "equipment": "Infusion Pump", "urgency": "Low", "hospital": "Not specified"},
    {"complaint": "The CT scanner has completely stopped working at Green Hospital.", "equipment": "CT Scanner", "urgency": "Critical", "hospital": "Green Hospital"},
    {"complaint": "The suction machine is showing repeated warning errors at City Hospital.", "equipment": "Suction Machine", "urgency": "High", "hospital": "City Hospital"},
    {"complaint": "The examination light has a loose switch at Metro Hospital.", "equipment": "Examination Light", "urgency": "Medium", "hospital": "Metro Hospital"},
    {"complaint": "The defibrillator casing has a minor scratch at Sunrise Hospital.", "equipment": "Defibrillator", "urgency": "Low", "hospital": "Sunrise Hospital"},
    {"complaint": "The anesthesia machine has completely failed at Green Hospital.", "equipment": "Anesthesia Machine", "urgency": "Critical", "hospital": "Green Hospital"}
]


def normalize(value):
    return str(value).strip().lower()


def evaluate():
    results = []

    total_correct = 0
    total_fields = 0
    exact_matches = 0

    for index, sample in enumerate(test_samples, start=1):
        print(f"\nTesting sample {index}/20...")

        result = triage_complaint(sample["complaint"])

        if result is None:
            predicted = {
                "equipment": "",
                "urgency": "",
                "hospital": "",
                "next_action": ""
            }
        else:
            predicted = {
                "equipment": result.equipment,
                "urgency": result.urgency,
                "hospital": result.hospital,
                "next_action": result.next_action
            }

        equipment_correct = normalize(predicted["equipment"]) == normalize(sample["equipment"])
        urgency_correct = normalize(predicted["urgency"]) == normalize(sample["urgency"])
        hospital_correct = normalize(predicted["hospital"]) == normalize(sample["hospital"])

        correct_fields = sum([
            equipment_correct,
            urgency_correct,
            hospital_correct
        ])

        total_correct += correct_fields
        total_fields += 3

        sample_exact = correct_fields == 3

        if sample_exact:
            exact_matches += 1

        results.append({
            "sample_id": index,
            "complaint": sample["complaint"],
            "expected_equipment": sample["equipment"],
            "predicted_equipment": predicted["equipment"],
            "equipment_correct": equipment_correct,
            "expected_urgency": sample["urgency"],
            "predicted_urgency": predicted["urgency"],
            "urgency_correct": urgency_correct,
            "expected_hospital": sample["hospital"],
            "predicted_hospital": predicted["hospital"],
            "hospital_correct": hospital_correct,
            "expected_next_action": "Manual review required",
            "predicted_next_action": predicted["next_action"],
            "next_action_correct": "Review manually",
            "correct_fields": correct_fields,
            "sample_exact_match": sample_exact
        })

        print(f"Correct fields: {correct_fields}/3")

    field_accuracy = (total_correct / total_fields) * 100
    exact_accuracy = (exact_matches / len(test_samples)) * 100

    field_names = list(results[0].keys())

    with open("accuracy.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=field_names)
        writer.writeheader()
        writer.writerows(results)

    print("\n===== ACCURACY RESULTS =====")
    print(f"Field accuracy (3 exact-match fields): {field_accuracy:.2f}%")
    print(f"Exact sample accuracy (3 fields): {exact_accuracy:.2f}%")
    print("Next-action accuracy requires manual review.")
    print("Results saved in accuracy.csv")


if __name__ == "__main__":
    evaluate()
