from algosdk import abi

from algokit_client_generator.utils import IOType, abi_type_to_python


def test_empty_tuple_and_zero_length_static_array_type() -> None:
    assert abi_type_to_python(abi.TupleType([]), IOType.OUTPUT) == "tuple[()]"
    assert abi_type_to_python(abi.ArrayStaticType(abi.UintType(64), 0), IOType.OUTPUT) == "tuple[()]"
    assert abi_type_to_python(abi.ArrayStaticType(abi.ByteType(), 0), IOType.INPUT) == "bytes | str | tuple[()]"
