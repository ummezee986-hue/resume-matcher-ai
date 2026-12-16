from src.matcher.data_gen import generate_dataset


def test_dataset_counts(tmp_path):
    candidates, jobs, applications = generate_dataset(
        seed=42,
        output_dir=tmp_path
    )

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200
