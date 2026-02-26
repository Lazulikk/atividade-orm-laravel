const express = require('express');
const { PrismaClient } = require('@prisma/client');

const prisma = new PrismaClient();
const app = express();
app.use(express.json());

app.post('/user/cadastro', async (req, res) => {
    try {
        const { name, email, password, id_profile } = req.body;

        const userExists = await prisma.user.findUnique({ where: { email } });
        if (userExists) {
            return res.json({ status: 400, message: "Email já cadastrado!" });
        }

        const user = await prisma.user.create({
            data: { name, email, password, id_profile },
            include: { profile: true }
        });

        res.json({
            status: 200,
            message: "Cadastro realizado com sucesso!",
            user: user
        });
    } catch (error) {
        res.status(500).json({ status: 500, message: error.message });
    }
});

app.get('/user', async (req, res) => {
    const users = await prisma.user.findMany({
        include: { profile: true }
    });
    res.json({
        status: 200,
        message: "Usuários encontrados com sucesso!",
        users: users
    });
});

app.put('/user/:id', async (req, res) => {
    const id = parseInt(req.params.id);
    try {
        const user = await prisma.user.update({
            where: { id },
            data: req.body
        });
        res.json({
            status: 200,
            message: "Usuários atualizado com sucesso!",
            user: user
        });
    } catch (error) {
        res.json({ status: 404, message: "Usuários não encontrado!" });
    }
});

app.delete('/user/:id', async (req, res) => {
    const id = parseInt(req.params.id);
    try {
        await prisma.user.delete({ where: { id } });
        res.json({ status: 200, message: "Usuário deletado com sucesso!" });
    } catch (error) {
        res.json({ status: 404, message: "Usuários não encontrado!" });
    }
});

const PORT = 3000;
app.listen(PORT, () => {
    console.log(`Servidor Express rodando em http://localhost:${PORT}`);
});