from SamplePackage import main_script
from SamplePackage.SubPackage import subscript

def main_program():
    main_script.report_main()
    subscript.report_sub()

def dummy_main():
    print("I am a dummy main.")


if __name__ == "__main__": # Entry point of the script call canbe set here
    main_program()
    print(f"Called {__name__}")
else:
    dummy_main()
    