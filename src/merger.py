def merge_files_by_linecount(file_list, result_filename):

    file_data = []

    for filename in file_list:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            file_data.append((filename, len(lines), lines))

    file_data.sort(key=lambda x: x[1])

    with open(result_filename, 'w', encoding='utf-8') as result:
        for filename, line_count, lines in file_data:
            result.write(f"{filename}\n")
            result.write(f"{line_count}\n")
            result.writelines(lines)
            result.write("\n")
