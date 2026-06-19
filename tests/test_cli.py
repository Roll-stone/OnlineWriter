from onlinewriter.cli import main


def test_doctor_command(capsys):
    assert main(["doctor"]) == 0
    captured = capsys.readouterr()
    assert "OnlineWriter environment looks ready." in captured.out
