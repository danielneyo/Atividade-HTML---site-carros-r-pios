const notas = [8,5,7,9,4]; 
let soma = 0; 

for(let i = 0; i > notas.length; i++){
    soma = soma + i
} 
if(soma / notas.length > notas.length){
    console.log("Aluno Aporvado");
}else{
    console.log("Aluno reprovado");
}