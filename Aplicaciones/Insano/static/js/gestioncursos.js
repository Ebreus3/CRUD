(function(){
    
const btnEliminacion=document.querySelectorAll('.btnEliminar');

    btnEliminacion.forEach(btn=>{
        btn.addEventListener('click',(e)=>{
            const confirmar=confirm('¿Estás seguro de que deseas eliminar este curso?');
            if(!confirmar){
            e.preventDefault();
            }
        });
    });
})();