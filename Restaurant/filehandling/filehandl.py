import json
class file_manage:
    def open_file(self,path):
        with open(path, "r") as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)

    def write_file(self,path,data):
            with open(path, "w") as f:
                json.dump(data, f, indent=4)