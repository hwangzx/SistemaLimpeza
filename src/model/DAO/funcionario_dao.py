from src.model.DAO.base_db import BaseBD

class Funcionario_DAO:

    def __init__(self):
        self.__conn = BaseBD('funcionario.json')

    def addFuncionario(self, data: dict):
        try:
            self.__conn.salve(data)
            return "Funcionario salvo com sucesso !"
        except Exception as e:
             raise ValueError("Erro no momento de salvar funcionario no banco de dados", e)

    def lerFuncionario(self):
        return self.__conn.readList()

    def deletarFuncionario(self, id_funcionario):
        nova_lista = [funcionario for funcionario in self.lerFuncionario() if funcionario["id_funcionario"] != id_funcionario]
        if len(nova_lista) == len(self.lerFuncionario()):
            raise ValueError("Nenhum funcionario encontrado !")

        self.__conn.salveList(nova_lista)
        print("Deletado com sucesso !")

    def buscarPorID(self, id):
        try:
            funcionarioEncontrado = [funcionario for funcionario in self.lerFuncionario() if funcionario["id"] == id][0]
            return funcionarioEncontrado
        except:
            raise ValueError("Funcionario não existe no sistema")