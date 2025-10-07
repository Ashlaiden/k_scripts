import ctypes
import os
import sys
import send2trash


def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False


def is_valid_directory(dirname):
    return os.path.isdir(dirname)


def get_directory():
    while True:
        path = input("Enter the Directory path: ")
        if is_valid_directory(path):
            return path
        else:
            continue


def get_all_files(dirname):
    if not os.path.exists(dirname):
        print('\nthis directory does not exist!\n')
        return

    files = os.listdir(dirname)

    return files


def remove_special_file_extension(dirname, ext):
    if not str(ext).startswith('.'):
        ext = f'.{str(ext)}'
    data = list()
    empty_dir = list()
    for root, dirs, files in os.walk(dirname):
        for file in files:
            # Get the full path of the file
            path_of_file = os.path.join(root, file)
            name, extension = os.path.splitext(path_of_file)
            if str(extension).lower() == str(ext).lower():
                data.append(path_of_file)
        if all(os.path.join(root, filename) in data for filename in files) and not dirs:
            # If all files in the directory are in the data list
            empty_dir.append(root)
    return data, empty_dir


def remove_special_file_extension_exclude_sub_folders(dirname, ext):
    if not str(ext).startswith('.'):
        ext = f'.{str(ext)}'
    data = list()
    empty_dir = list()
    for file in os.listdir(dirname):
        # Get the full path of the file
        path_of_file = os.path.join(dirname, file)
        name, extension = os.path.splitext(path_of_file)
        if str(extension).lower() == str(ext).lower():
            data.append(path_of_file)
    if all(os.path.join(dirname, filename) in data for filename in os.listdir(dirname)):
        # If all files in the directory are in the data list
        empty_dir.append(dirname)
    return data, empty_dir


def check_file_name(file, char):
    name, ect = os.path.splitext(file)
    if char in str(name):
        return True
    else:
        return False


def remove_special_file_name(dirname, char):
    data = list()
    empty_dir = list()
    for root, dirs, files in os.walk(dirname):
        for filename in files:
            # Get the filename without extension
            file_name_without_extension, file_extension = os.path.splitext(filename)
            # Check if the filename contains the specified character
            if char in file_name_without_extension:
                file_path = os.path.join(root, filename)
                data.append(file_path)
        if all(os.path.join(root, filename) in data for filename in files) and not dirs:
            # If all files in the directory are in the data list
            empty_dir.append(root)
    return data, empty_dir


def delete_files_with_char_exclude_sub_folders(dirname, char):
    data = list()
    empty_dir = list()
    for filename in os.listdir(dirname):
        # Get the full file path
        file_path = os.path.join(dirname, filename)
        # Check if it is a file
        if os.path.isfile(file_path):
            # Get the filename without extension
            file_name_without_extension, file_extension = os.path.splitext(filename)
            # Check if the filename contains the specified character
            if char in file_name_without_extension:
                data.append(file_path)
    if all(os.path.join(dirname, filename) in data for filename in os.listdir(dirname)):
        # If all files in the directory are in the data list
        empty_dir.append(dirname)
    return data, empty_dir


def delete_files_by_list(list_of_files):
    for path in list_of_files:
        try:
            send2trash.send2trash(path)
            print(f"Deleted - {path}")
        except OSError as e:
            print(f"--- Error - {path} - {e.strerror}")


def delete_empty_dir(empty_dir):
    final_dir = list()
    for path in empty_dir:
        if os.listdir(path):
            for item in os.listdir(path):
                if os.path.isfile(item):
                    continue
                else:
                    for root, dirs, files in os.walk(path, topdown=False):
                        # Check if the directory is empty
                        if not dirs and not os.listdir(root):
                            # If empty, remove the directory
                            final_dir.append(root)
        else:
            final_dir.append(path)
    empty_dir = final_dir

    print('\n\n\nDelete all directories that have all files in them deleted and no other folders in them....')
    for index, path in enumerate(empty_dir, start=1):
        print(f'{index}- {path}')
    print(f'\n\nTotal File: {len(empty_dir)} Directory\n\n')
    confirm_delete = input('confirm to continue(Y/N/E fro edit): ')
    if confirm_delete.lower() == 'y':
        pass
    elif confirm_delete.lower() == 'n':
        print('\n\nDelete Process Cancelled.\n\n')
        return
    elif confirm_delete.lower() == 'e':
        change = str(input('\n\nEnter number of directory do you want remove from list.(e.g., 5,6,9 or 5-12 or both 5-12,1,22-25,16): '))
        edited_data = remove_item_from_list(data_list=empty_dir, columns=change)
        if edited_data is not None:
            for path in edited_data:
                print(f'- {path}')
            print(f'\n\n\nTotal files: {len(edited_data)} Directory\n')
            print(f'Total removed from list: {len(empty_dir) - len(edited_data)} Item\n\n')
            confirmation = str(input('\nDo you want to continue?(Y/N): '))
            empty_dir = edited_data
        else:
            confirmation = str(
                input('\n\n- Error - Edition did not completed!...Do you want to continue with previous data? (Y/N): '))
        if confirmation.lower() == 'y':
            pass
        elif confirmation.lower() == 'n':
            input('\n\n\nPress any key to restart program...')
            return
        else:
            print('\nInvalid operation!\n')
            return
    else:
        print('\n\nInvalid input, Process cancelled.\n\n')
        return
    for path in empty_dir:
        try:
            if os.path.isdir(path) and not os.listdir(path):
                send2trash.send2trash(path)
                print(f"Directory Deleted - {path}")
            else:
                print(f"--- Skipped - {path} - Not an empty directory")
        except OSError as e:
            print(f"--- Error - {path} - {e.strerror}")


def get_empty_directories(path):
    data = list()
    # Walk through the directory from bottom up
    for root, dirs, _ in os.walk(path, topdown=False):
        # Check if the directory is empty
        if not dirs and not os.listdir(root):
            # If empty, remove the directory
            data.append(root)
    return data


def remove_item_from_list(data_list, columns):
    result = []
    final_result = list()
    if ',' in str(columns):
        temp = columns.split(',')
        for i in temp:
            if '-' in i:
                start, end = map(int, i.split('-'))
                if not end >= start:
                    start, end = end, start
                result_set = set(result)  # Convert the list to a set for faster lookup
                # print(f'result_set: {result_set}')
                result.extend(num for num in range(start, end + 1) if num not in result_set)
            elif str(i).isdigit() and int(i) not in result:
                result.append(int(i))
        # result = [int(x) for x in columns.split(',')]
        # print(result)
        return [data_list[i] for i in range(len(data_list)) if i + 1 not in result]
    elif '-' in str(columns):
        col = str(columns).split('-')
        if len(col) < 2:
            print('Invalid input,')
            return None
        start, end = map(int, columns.split('-'))
        if not end >= start:
            start, end = end, start
        # result.extend(range(start, end + 1))
        result_set = set(result)  # Convert the list to a set for faster lookup
        result.extend(num for num in range(start, end + 1) if num not in result_set)
        return [data_list[i] for i in range(len(data_list)) if i+1 not in result]
    else:
        print('Invalid input!')
        return None


def remove_empty_directories(empty_dirs):
    for path in empty_dirs:
        try:
            if os.path.isdir(path) and not os.listdir(path):
                send2trash.send2trash(path)
                print(f"Directory Deleted - {path}")
            else:
                print(f"--- Skipped - {path} - Not an empty directory")
        except OSError as e:
            print(f"--- Error - {path} - {e.strerror}")


def main():
    exit_flag = False
    rm_emp_dir = True
    is_file_list = True
    while not exit_flag:
        data = list()
        dir_list = list()
        # Clear the screen
        os.system('cls' if os.name == 'nt' else 'clear')
        # Move cursor to the top
        print("\033[H", end="")
        print(f'Remove Empty Directories : {rm_emp_dir}')
        print('Please choose an option below:')
        print('\t1 - Remove all file with extension - also applied to subfolders (example .txt)')
        print('\t2 - Remove all file with extension - just search in root folder (example .txt)')
        print('\t3 - Remove all file whose names contain word or letter or character (! - also applied to all subfolders - !)')
        print('\t4 - Remove all file whose names contain word or letter or character (! - just files in root folder - !)')
        print('\t5 - Remove all empty directories - also applied to all subfolders in root path!')
        if rm_emp_dir:
            print('\t6 - Disable remove empty directories.')
        else:
            print('\t6 - Enable remove empty directories.')
        print('\t0 - Exit')
        option = int(input('Enter your choice: '))
        match option:
            case 1:
                path = get_directory()
                ext = str(input('Enter extension: '))
                print('Searching for files...')
                data, dir_list = remove_special_file_extension(path, ext)
            case 2:
                path = get_directory()
                ext = str(input('Enter extension: '))
                print('Searching for files...')
                data, dir_list = remove_special_file_extension_exclude_sub_folders(path, ext)
            case 3:
                path = get_directory()
                char = str(input('Enter character: '))
                print('Searching for files...')
                data, dir_list = remove_special_file_name(path, char)
            case 4:
                path = get_directory()
                char = str(input('Enter character: '))
                print('Searching for files...')
                data, dir_list = delete_files_with_char_exclude_sub_folders(path, char)
            case 5:
                path = get_directory()
                print('Searching for empty directories...')
                data = get_empty_directories(path)
            case 6:
                if rm_emp_dir:
                    rm_emp_dir = False
                else:
                    rm_emp_dir = True
                continue
            case 0:
                exit_flag = True
                break
            case _:
                print('Invalid input, restarting program...\n\n\n')
                input('\n\n\nPress any key to restart program...')
                continue
        if data:
            print('Will Be Deleted:\n')
            for index, path in enumerate(data, start=1):
                print(f'{index}- {path}')
            print(f'\n\n\nTotal files: {len(data)} File\n\n')
            confirm_deletion = input('\n\n\nDo you want to continue?(Y/N/E for edit): ')
            if confirm_deletion.lower() == 'y':
                if is_file_list:
                    delete_files_by_list(data)
                    if rm_emp_dir and dir_list != []:
                        delete_empty_dir(dir_list)
                else:
                    remove_empty_directories(data)
                input('\n\n\nPress any key to restart program...')
                continue
            elif confirm_deletion.lower() == 'n':
                print('\nDelete Process Canceled.\n')
                input('\n\n\nPress any key to restart program...')
                continue
            elif confirm_deletion.lower() == 'e':
                change = str(input('\n\nEnter number of file do you want remove from list.(e.g., 5,6,9 or 5-12 or both 5-12,1,22-25,16): '))
                edited_data = remove_item_from_list(data_list=data, columns=change)
                if edited_data is not None:
                    for path in edited_data:
                        print(f'- {path}')
                    print(f'\n\n\nTotal files: {len(edited_data)} File\n\n')
                    print(f'Total removed from list: {len(data) - len(edited_data)} Item\n\n')
                    confirmation = str(input('\nDo you want to continue?(Y/N): '))
                    data = edited_data
                else:
                    confirmation = str(input('\n\n- Error - Edition did not completed!...Do you want to continue with previous data? (Y/N): '))
                if confirmation.lower() == 'y':
                    pass
                elif confirmation.lower() == 'n':
                    input('\n\n\nPress any key to restart program...')
                    continue
                else:
                    print('\nInvalid operation!\n')
                    input('\n\n\nPress any key to restart program...')
                    continue
                if is_file_list:
                    delete_files_by_list(data)
                    if rm_emp_dir and dir_list != []:
                        delete_empty_dir(dir_list)
                else:
                    remove_empty_directories(data)
            else:
                print('\nInvalid operation!\n')
                input('\n\n\nPress any key to restart program...')
                continue
        else:
            print('\n\n- 404 - No Files Found!')
            input('\n\n\nPress any key to restart program...')
            continue


if __name__ == '__main__':
    try:
        if os.name == 'nt':
            if not is_admin():
                # Re-run the script with admin rights
                ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, __file__, None, 1)
                sys.exit()
        main()
    except Exception as e:
        print(f'Error - {e}')
        input('\n\n\nPress any key to Exit...')
        exit()



