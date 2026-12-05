import pytest
from pydantic import ValidationError

from Backend.schema import MachineData


def test_machine_data_valid_one_hot():
    data = MachineData(
        Air_temperature__K_=300.0,
        Process_temperature__K_=310.0,
        Rotational_speed__rpm_=1500.0,
        Torque__Nm_=40.0,
        Tool_wear__min_=100.0,
        Type_H=1,
        Type_L=0,
        Type_M=0,
    )
    assert data.Type_H == 1


@pytest.mark.parametrize(
    "type_h,type_l,type_m",
    [
        (0, 0, 0),
        (1, 1, 0),
        (1, 1, 1),
    ],
)
def test_machine_data_invalid_one_hot(type_h, type_l, type_m):
    with pytest.raises(ValidationError, match="Exactly one Type must be 1"):
        MachineData(
            Air_temperature__K_=300.0,
            Process_temperature__K_=310.0,
            Rotational_speed__rpm_=1500.0,
            Torque__Nm_=40.0,
            Tool_wear__min_=100.0,
            Type_H=type_h,
            Type_L=type_l,
            Type_M=type_m,
        )
