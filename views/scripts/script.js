$(document).ready(function () {
    get_all_tasks();
});

function get_all_tasks() {
    $.ajax({
        url: "/all/tasks",
        method: "GET",
        dataType: "json",
        success: function (response) {
            let tasks = JSON.parse(response);
            let taskTableBody = $("#taskTableBody");
            taskTableBody.empty();
            for (let i = 0; i < tasks.length; i++) {
                let task = tasks[i];

                // Convert MongoDB Extended JSON fields
                let id = task._id?.$oid || task._id;
                let createdAt = task.created_at?.$date || task.created_at;
                if (createdAt) {
                    createdAt = moment(createdAt).format("YYYY-MM-DD");
                }

                let row = $("<tr>");
                row.append($("<td>").text(i + 1));
                row.append($("<td>").text(task.title));
                row.append($("<td>").text(task.description));
                row.append($("<td>").text(createdAt));
                let actionTd = $(`
            <td>
                <button class="btn btn-primary" onclick="edit_task('${id}')">Edit</button>
                <button class="btn btn-danger" onclick="delete_task('${id}')">Delete</button>
            </td>
        `);

                row.append(actionTd);
                taskTableBody.append(row);
            }
        },
        error: function (xhr, status, error) {
            console.log(error);
        },
    });
}

function edit_task(task_id) {
    $.ajax({
        url: "/task/detail/" + task_id,
        method: "GET",
        dataType: "json",
        success: function (response) {
            let task = JSON.parse(response);
            let id = task._id?.$oid || task._id;
            let title = task.title;
            let description = task.description;
            let modal = $("#updateModal");
            modal.find("input[name='title']").val(title);
            modal.find("input[name='description']").val(description);
            $("#updateajax").attr("data-id", id);
            modal.modal("show");
        },
        error: function (xhr, status, error) {
            console.log(error);
        },
    })
}

$("#updateajax").click(function (e) {
    e.preventDefault();
    update_task($(this).attr("data-id"));
});
function update_task(task_id) {
    let modal = $("#updateModal");
    let title = modal.find("input[name='title']").val();
    let description = modal.find("input[name='description']").val();

    $.ajax({
        url: "/update/task/" + task_id,
        method: "POST",
        data: {
            title: title,
            description: description,
        },
        success: function (response) {
            modal.modal("hide");
            Swal.fire("Updated!", "Task updated successfully", "success");
            get_all_tasks();
        },
        error: function (xhr, status, error) {
            console.log(error);
        },
    });
}

function delete_task(task_id) {
    $.ajax({
        url: "/delete/task/" + task_id,
        method: "DELETE",
        success: function (response) {
            Swal.fire("Deleted!", "Task deleted successfully", "success");
            get_all_tasks();

        },
        error: function (xhr, status, error) {
            toaster.error("Error deleting task");
            console.log(error);
        },
    });
}

