import os
import shutil

def copystatic(src, dst):

    if os.path.exists(src):
        static_files = os.listdir(src)
        for file in static_files:
            file_path = os.path.join(src, file)
            if os.path.isfile(file_path):
                shutil.copy(file_path, dst)
    
            else:
                directory_path = os.path.join(dst, file)
                os.mkdir(directory_path)
            
                copystatic(file_path, directory_path)



