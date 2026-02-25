from src.models.train_model import train_model


def test_train_model_with_no_data_dir_does_not_crash(tmp_path):
    empty_data_dir = tmp_path / "gestures"
    train_model(str(empty_data_dir), epochs=1, batch_size=2)
